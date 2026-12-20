#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const ts = require(path.resolve(process.argv[2], 'node_modules/typescript'));
const snapshot = path.resolve(process.argv[2]);
const databasePath = path.resolve('data/battle/gen9_battle_database.json');
const outputPath = path.resolve('data/battle/gen9_behavior_source_map.json');
const reportPath = path.resolve('docs/battle/GEN9_BEHAVIOR_SOURCE_MAP_AUDIT.md');
const db = JSON.parse(fs.readFileSync(databasePath, 'utf8'));

function walk(dir) {
  return fs.readdirSync(dir, {withFileTypes:true}).flatMap(e => {
    const p = path.join(dir, e.name);
    return e.isDirectory() ? walk(p) : e.isFile() && p.endsWith('.ts') ? [p] : [];
  });
}
function propName(n) {
  if (ts.isIdentifier(n) || ts.isStringLiteral(n) || ts.isNumericLiteral(n)) return n.text;
  return null;
}
function isFunction(n) {
  return n && (ts.isArrowFunction(n) || ts.isFunctionExpression(n) || ts.isMethodDeclaration(n));
}
function collectFunctions(node, prefix, sf, out) {
  if (!node) return;
  if (ts.isObjectLiteralExpression(node)) {
    for (const p of node.properties) {
      if (ts.isPropertyAssignment(p)) {
        const key = propName(p.name);
        if (!key) continue;
        const current = prefix ? prefix + '.' + key : key;
        if (isFunction(p.initializer)) {
          const pos = sf.getLineAndCharacterOfPosition(p.name.getStart(sf));
          out.push({hook:current,line:pos.line+1});
        } else collectFunctions(p.initializer,current,sf,out);
      } else if (ts.isMethodDeclaration(p)) {
        const key = propName(p.name);
        if (!key) continue;
        const pos = sf.getLineAndCharacterOfPosition(p.name.getStart(sf));
        out.push({hook:prefix ? prefix+'.'+key : key,line:pos.line+1});
      } else if (ts.isShorthandPropertyAssignment(p)) {
        // Referenced callbacks are resolved through the source symbol, not guessed here.
      }
    }
  } else if (ts.isArrayLiteralExpression(node)) {
    node.elements.forEach((e,i)=>collectFunctions(e,prefix+'['+i+']',sf,out));
  }
}
const files = walk(path.join(snapshot,'data'));
const sourceFiles = files.map(file => {
  const text = fs.readFileSync(file,'utf8');
  return {file,text,sf:ts.createSourceFile(file,text,ts.ScriptTarget.Latest,true,ts.ScriptKind.TS)};
});
const collections = [
  ['pokemon','pokedex'],['moves','moves'],['abilities','abilities'],['items','items'],['conditions','conditions']
];
const map = {schemaVersion:1,sourceCommit:'fffbaec21d70695badea6bdf6b6c2d2747c56954',generatedFrom:'data/battle/gen9_battle_database.json',collections:{}};
const targetIds = new Set(collections.flatMap(([name]) => (db[name] || []).filter(x => x.behaviorHooks && x.behaviorHooks.length).map(x => x.id)));
const sourceIndex = new Map();
for (const sfrec of sourceFiles) {
  function visit(node) {
    if (ts.isPropertyAssignment(node) && ts.isObjectLiteralExpression(node.initializer)) {
      const id = propName(node.name);
      if (id && targetIds.has(id)) {
        const found=[];
        collectFunctions(node.initializer,'',sfrec.sf,found);
        if (found.length) {
          const pos=sfrec.sf.getLineAndCharacterOfPosition(node.name.getStart(sfrec.sf));
          const candidate={file:path.relative(snapshot,sfrec.file).replace(/\\\\/g,'/'),entryLine:pos.line+1,callbacks:found};
          if (!sourceIndex.has(id)) sourceIndex.set(id,[]);
          sourceIndex.get(id).push(candidate);
        }
      }
    }
    ts.forEachChild(node,visit);
  }
  visit(sfrec.sf);
}
let total=0, mapped=0, unmapped=0, hookCount=0;
for (const [collection] of collections) {
  const entries = db[collection] || [];
  const out = [];
  for (const entity of entries) {
    const hooks = entity.behaviorHooks || [];
    if (!hooks.length) continue;
    total++;
    hookCount += hooks.length;
    const sourceCategory = collection === 'pokemon' ? 'conditions' : collection;
    const allowedFiles = new Set([`data/${sourceCategory}.ts`, `data/mods/gen9/${sourceCategory}.ts`]);
    const lookupId = collection === 'pokemon' && entity.baseSpecies
      ? entity.baseSpecies.toLowerCase().replace(/[^a-z0-9]/g, '')
      : entity.id;
    const candidates = (sourceIndex.get(lookupId) || []).filter(candidate => allowedFiles.has(candidate.file));
    const resolved = hooks.map(hook => {
      const matches=[];
      for (const candidate of candidates) {
        for (const cb of candidate.callbacks) {
          if (cb.hook === hook) matches.push({file:candidate.file,entryLine:candidate.entryLine,callbackLine:cb.line});
        }
      }
      return {hook,sourceMatches:matches};
    });
    const fullyMapped = resolved.every(x=>x.sourceMatches.length>0);
    if (fullyMapped) mapped++; else unmapped++;
    out.push({id:entity.id,name:entity.name||entity.id,expectedHooks:hooks,fullyMapped,resolved});
  }
  map.collections[collection]=out;
}
map.summary={entitiesWithHooks:total,fullyMappedEntities:mapped,entitiesWithUnmappedHooks:unmapped,totalHookReferences:hookCount,sourceFilesScanned:sourceFiles.length};
fs.mkdirSync(path.dirname(outputPath),{recursive:true});
fs.writeFileSync(outputPath,JSON.stringify(map,null,2)+'\n');
const rows=Object.entries(map.collections).map(([name,entries])=>{
 const refs=entries.reduce((n,e)=>n+e.expectedHooks.length,0);
 const unresolved=entries.reduce((n,e)=>n+e.resolved.filter(h=>!h.sourceMatches.length).length,0);
 return '| '+name+' | '+entries.length+' | '+entries.filter(e=>e.fullyMapped).length+' | '+unresolved+' | '+refs+' |';
}).join('\n');
const md = [
"# Audit — correspondance des hooks Gen9 avec les sources",
"",
"Date de génération : 2026-12-20",
"",
"## Objet",
"",
"Relier les propriétés " + String.fromCharCode(96) + "behaviorHooks" + String.fromCharCode(96) + " de la base statique Gen9 aux définitions TypeScript conservées dans le snapshot Showdown épinglé. Le fichier JSON de correspondance contient, pour chaque entrée avec hooks, les fichiers candidats, la ligne de définition et les lignes des callbacks trouvés.",
"",
"Source Showdown : " + String.fromCharCode(96) + "fffbaec21d70695badea6bdf6b6c2d2747c56954" + String.fromCharCode(96) + ".",
"",
"## Résumé",
"",
"- Fichiers TypeScript parcourus sous " + String.fromCharCode(96) + "snapshot/data/" + String.fromCharCode(96) + " : " + sourceFiles.length,
"- Entrées de la base possédant au moins un hook : " + total,
"- Entrées dont tous les hooks ont une correspondance source textuelle : " + mapped,
"- Entrées ayant au moins un hook non résolu automatiquement : " + unmapped,
"- Références de hooks inspectées : " + hookCount,
"",
"| Collection | Entrées avec hooks | Entrées entièrement résolues | Hooks non résolus | Références de hooks |",
"|---|---:|---:|---:|---:|",
rows,
"",
"## Limites importantes",
"",
"Cette analyse établit une correspondance statique entre les noms de hooks du Dex et les fonctions présentes dans les objets de données TypeScript. Elle ne prouve pas à elle seule le comportement complet en jeu : certaines fonctions peuvent être référencées par nom, héritées, fusionnées par les mods ou déléguées à " + String.fromCharCode(96) + "sim/" + String.fromCharCode(96) + ". Une absence de correspondance textuelle n'est donc pas la preuve d'une absence de comportement.",
"",
"Les lignes source permettent de retrouver rapidement les définitions. Les méthodes appelées par ces callbacks et leur ordre d'exécution dans " + String.fromCharCode(96) + "sim/" + String.fromCharCode(96) + " devront être examinés dans une analyse fonctionnelle distincte.",
"",
"Aucun code de moteur n'a été copié dans le runtime de Sunset Arise et aucun combat n'a été exécuté par cette étape."
].join('\n')
fs.writeFileSync(reportPath,md);
console.log(JSON.stringify(map.summary));

// Trigger a fresh workflow run after the workflow definition is installed.

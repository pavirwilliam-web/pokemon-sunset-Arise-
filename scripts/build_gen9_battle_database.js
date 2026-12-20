#!/usr/bin/env node
'use strict';

// Build a static Gen 9 reference database from a pinned Pokémon Showdown snapshot.
// Executable callbacks are deliberately not copied into JSON; their hook names are retained.
const fs = require('node:fs');
const path = require('node:path');

const SHOWDOWN_DIR = path.resolve(process.argv[2] || '.cache/pokemon-showdown');
const OUTPUT = path.resolve('data/battle/gen9_battle_database.json');
const SHOWDOWN_COMMIT = 'fffbaec21d70695badea6bdf6b6c2d2747c56954';
const NATIONAL_DEX_GEN9_MAX = 1025;

const { Dex } = require(path.join(SHOWDOWN_DIR, 'dist/sim'));
const dex = Dex.forGen(9);

function functionPaths(value, prefix = '', seen = new WeakSet(), out = []) {
  if (!value || typeof value !== 'object' || seen.has(value)) return out;
  seen.add(value);
  for (const [key, child] of Object.entries(value)) {
    const current = prefix ? prefix + '.' + key : key;
    if (typeof child === 'function') out.push(current);
    else if (child && typeof child === 'object') functionPaths(child, current, seen, out);
  }
  return out.sort();
}

function plain(value, seen = new WeakSet()) {
  if (value === null || typeof value === 'string' || typeof value === 'number' || typeof value === 'boolean') {
    return value;
  }
  if (typeof value === 'function' || typeof value === 'undefined') return undefined;
  if (Array.isArray(value)) {
    return value.map(item => plain(item, seen)).filter(item => item !== undefined);
  }
  if (typeof value !== 'object' || seen.has(value)) return undefined;
  seen.add(value);
  const out = {};
  for (const [key, child] of Object.entries(value)) {
    if (typeof child === 'function' || typeof child === 'undefined') continue;
    const converted = plain(child, seen);
    if (converted !== undefined) out[key] = converted;
  }
  seen.delete(value);
  return out;
}

function entity(record) {
  const result = plain(record);
  const hooks = functionPaths(record);
  if (hooks.length) result.behaviorHooks = hooks;
  return result;
}

function standardGen9(record) {
  return record && record.exists !== false && Number(record.gen) >= 1 &&
    Number(record.gen) <= 9 && !record.isNonstandard;
}

const pokemon = dex.species.all()
  .filter(p => standardGen9(p) && Number(p.num) > 0 && Number(p.num) <= NATIONAL_DEX_GEN9_MAX)
  .map(entity)
  .sort((a, b) => a.num - b.num || a.name.localeCompare(b.name));

const moves = dex.moves.all()
  .filter(standardGen9)
  .map(entity)
  .sort((a, b) => a.num - b.num || a.name.localeCompare(b.name));

const abilities = dex.abilities.all()
  .filter(standardGen9)
  .map(entity)
  .sort((a, b) => a.num - b.num || a.name.localeCompare(b.name));

const items = dex.items.all()
  .filter(standardGen9)
  .map(entity)
  .sort((a, b) => a.num - b.num || a.name.localeCompare(b.name));

const natures = dex.natures.all()
  .filter(n => n.exists !== false && Number(n.gen) <= 9 && !n.isNonstandard)
  .map(entity)
  .sort((a, b) => a.name.localeCompare(b.name));

const types = Object.entries(dex.data.TypeChart)
  .filter(([, value]) => !value.isNonstandard)
  .map(([id, value]) => ({ id, ...plain(value) }))
  .sort((a, b) => a.id.localeCompare(b.id));

const GEN9_EXCLUDED_CONDITIONS = new Set(['dynamax', 'hail']);
const GEN9_TERRAINS = [
  { id: 'electricterrain', name: 'Electric Terrain', generation: 6, gen9Applicable: true, behaviorStatus: 'document-separately' },
  { id: 'grassyterrain', name: 'Grassy Terrain', generation: 6, gen9Applicable: true, behaviorStatus: 'document-separately' },
  { id: 'mistyterrain', name: 'Misty Terrain', generation: 6, gen9Applicable: true, behaviorStatus: 'document-separately' },
  { id: 'psychicterrain', name: 'Psychic Terrain', generation: 7, gen9Applicable: true, behaviorStatus: 'document-separately' },
];

const conditions = Object.entries(dex.data.Conditions)
  .map(([id, value]) => {
    const hooks = functionPaths(value);
    const result = { id, ...plain(value) };
    result.conditionCategory = value.effectType === 'Status' ? 'major-status'
      : value.effectType === 'Weather' ? 'weather'
      : ['arceus', 'silvally', 'zacian', 'zamazenta'].includes(id) ? 'form-or-ability-state'
      : 'volatile-or-engine-internal';
    result.gen9Applicability = GEN9_EXCLUDED_CONDITIONS.has(id) ? 'excluded-from-gen9-reference' : 'review-before-gameplay-use';
    if (hooks.length) result.behaviorHooks = hooks;
    return result;
  })
  .sort((a, b) => a.id.localeCompare(b.id));

const moveIds = new Set(moves.map(move => move.id));
const learnsets = {};
const learnsetInheritance = {};
function gen9Learnset(speciesId) {
  const raw = dex.species.getLearnsetData(speciesId);
  if (!raw || !raw.learnset) return {};
  const result = {};
  for (const [moveId, sources] of Object.entries(raw.learnset)) {
    if (!moveIds.has(moveId)) continue;
    const currentSources = sources.filter(source => /^9/.test(source));
    if (currentSources.length) result[moveId] = currentSources;
  }
  return result;
}
for (const species of pokemon) {
  let gen9Moves = gen9Learnset(species.id);
  if (!Object.keys(gen9Moves).length && species.baseSpecies && species.baseSpecies !== species.name) {
    const baseSpecies = dex.species.get(species.baseSpecies);
    if (baseSpecies.exists) {
      const inherited = gen9Learnset(baseSpecies.id);
      if (Object.keys(inherited).length) {
        gen9Moves = inherited;
        learnsetInheritance[species.id] = baseSpecies.id;
      }
    }
  }
  if (Object.keys(gen9Moves).length) learnsets[species.id] = gen9Moves;
}

const database = {
  schemaVersion: 1,
  title: 'Pokémon Sunset Arise — Gen 9 Battle Database',
  scope: {
    generation: 9,
    referenceGames: ['Pokémon Scarlet', 'Pokémon Violet'],
    contentBaseline: 'The Teal Mask and The Indigo Disk included where represented in this pinned Showdown data snapshot',
    nationalDexLimit: NATIONAL_DEX_GEN9_MAX,
    battleRules: 'Generation 9 mechanics reference; competitive format bans and tiers are not applied as game rules.',
    exclusions: ['Nonstandard/Past/Future/Custom entries', 'Pokémon with National Dex numbers above 1025'],
  },
  source: {
    project: 'Pokémon Showdown',
    repository: 'https://github.com/smogon/pokemon-showdown',
    commit: SHOWDOWN_COMMIT,
    commitUrl: 'https://github.com/smogon/pokemon-showdown/commit/' + SHOWDOWN_COMMIT,
    license: 'MIT',
    licenseFile: 'docs/third-party/pokemon-showdown/LICENSE.md',
    dataFiles: [
      'data/pokedex.ts', 'data/moves.ts', 'data/abilities.ts', 'data/items.ts',
      'data/typechart.ts', 'data/conditions.ts', 'data/natures.ts', 'data/learnsets.ts',
    ],
    extraction: 'Pokémon Showdown Dex API for generation 9; only standard entries are included.',
    attribution: 'Pokémon Showdown contributors; see the accompanying MIT license notice.',
  },
  notes: {
    staticDataOnly: true,
    executableEffectsIncluded: false,
    executableEffectsExplanation: 'JavaScript/TypeScript callbacks cannot be represented as executable JSON. Their hook/property paths are retained as behaviorHooks for later documentation and implementation.',
    localization: 'Names are retained in the source language (English); French localization is a separate documentation/data task.',
    legalScope: 'The MIT license applies to the covered Pokémon Showdown software/data. It does not grant rights to Pokémon trademarks, game content, or third-party artwork.',
  },
  mechanics: {
    terastallization: {
      enabledInReferenceGeneration: true,
      stellarTypePresent: types.some(type => type.id === 'stellar'),
      implementationStatus: 'Reference data only; battle behavior must be documented and implemented separately.',
    },
    statistics: ['hp', 'atk', 'def', 'spa', 'spd', 'spe'],
    conditionClassification: 'Conditions are classified by broad role; gen9Applicability=review-before-gameplay-use means the entry must not be activated blindly.',
    typeEffectivenessEncoding: 'Showdown TypeChart damageTaken values: 0=neutral, 1=weakness, 2=resistance, 3=immunity; confirm/translate in the consumer layer.',
  },
  counts: {
    pokemon: pokemon.length,
    moves: moves.length,
    abilities: abilities.length,
    items: items.length,
    types: types.length,
    conditions: conditions.length,
    terrains: GEN9_TERRAINS.length,
    natures: natures.length,
    speciesWithGen9Learnsets: Object.keys(learnsets).length,
    inheritedFormLearnsets: Object.keys(learnsetInheritance).length,
    gen9LearnsetEntries: Object.values(learnsets).reduce((sum, set) => sum + Object.keys(set).length, 0),
  },
  pokemon,
  moves,
  abilities,
  items,
  types,
  conditions,
  terrains: GEN9_TERRAINS,
  natures,
  learnsets,
  learnsetInheritance,
};

if (!pokemon.length || !moves.length || !abilities.length || !items.length || !types.length || !conditions.length) {
  throw new Error('One or more required Gen 9 datasets are empty; refusing to write an incomplete database.');
}
if (!types.some(type => type.id === 'stellar')) {
  throw new Error('Stellar type is missing; refusing to write a database that does not meet the Gen 9 scope.');
}
if (pokemon.some(p => p.num > NATIONAL_DEX_GEN9_MAX) || moves.some(m => m.gen > 9)) {
  throw new Error('A post-Gen-9 entry passed the filter; refusing to write.');
}

fs.mkdirSync(path.dirname(OUTPUT), { recursive: true });
fs.writeFileSync(OUTPUT, JSON.stringify(database, null, 2) + '\n', 'utf8');
const bytes = fs.statSync(OUTPUT).size;
console.log(JSON.stringify({ output: OUTPUT, bytes, counts: database.counts }, null, 2));

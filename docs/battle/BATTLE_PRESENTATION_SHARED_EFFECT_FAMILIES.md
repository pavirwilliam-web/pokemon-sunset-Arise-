# Bibliothèque des familles d'effets visuels et sonores partagés

Date : 21 décembre 2026  
Statut : catalogue de conception ; identifiants logiques uniquement, aucune ressource média n'est déclarée acquise ou intégrée.  
Dépendances : [contrat de données des animations](BATTLE_PRESENTATION_ANIMATION_DATA_CONTRACT.md), [catalogue des événements](BATTLE_PRESENTATION_EVENT_CATALOG.md), [matrice événement → ressources](BATTLE_PRESENTATION_EVENT_ASSET_MAPPING.md), [schéma JSON v1](schemas/battle-presentation-event.schema.json).

## 1. Objectif et règle de réutilisation

Cette bibliothèque définit les familles d'effets génériques qui peuvent être partagées par plusieurs attaques et événements. Elle sert à éviter de fabriquer une animation complète différente pour chaque attaque lorsque seule la couleur, la forme du projectile, le rythme ou l'impact varie.

Une attaque peut combiner :
1. une préparation ou pose du Pokémon utilisateur ;
2. un effet de déplacement (projectile, rayon, onde, contact, zone) ;
3. un impact ou une réaction de cible ;
4. un éventuel effet secondaire déjà confirmé par le domaine (statut, changement de statistiques, recul, etc.).

Le catalogue de familles ne décide jamais si un effet se produit. Il ne fait que choisir une présentation à partir des identifiants et résultats autoritaires.

**Trois niveaux de réutilisation :**
- **Commun** : animation et son génériques utilisés tels quels.
- **Variante paramétrée** : même séquence, avec palette, taille, direction, ancrage ou intensité définis par des données bornées.
- **Dédié** : animation particulière lorsque la silhouette, la chorégraphie ou l'identité de l'attaque est importante.

La variante ne doit jamais exécuter du code, charger une URL libre ou contenir une formule de combat.

## 2. Identifiants et résolution des familles

Les clés sont des identifiants logiques proposés, pas des noms de fichiers.

- Animation : `fx.move.{visualClass}`, `fx.impact.{impactClass}`, `fx.status.{statusId}`.
- Audio : `sfx.move.{audioClass}`, `sfx.impact.{impactClass}`, `sfx.status.{statusId}`.
- Fallback : `fallback.fx.{visualClass}`, `fallback.sfx.{audioClass}`.

La table locale versionnée de contenu associe un `moveId` à :
- un `visualClass` principal ;
- zéro ou plusieurs modificateurs visuels autorisés ;
- un `audioClass` de recherche, si un son dédié est attendu ;
- un identifiant d'animation dédiée, lorsqu'une exception existe ;
- une note de revue artistique.

Cette table est une donnée de contenu locale. Elle n'ajoute aucun champ au schéma d'événement v1 et n'est jamais acceptée depuis le client distant. Les classes sont résolues à partir des IDs d'attaque connus par la version de contenu du combat.

## 3. Familles d'animation des attaques

| Famille visuelle | Clé logique | Construction visuelle de base | Variantes contrôlées |
|---|---|---|---|
| Contact physique | `fx.move.contact` | Déplacement bref de l'utilisateur ou impact sur la cible ; aucun déplacement de position métier | léger/puissant, frontal/latéral, un coup/multi-coups |
| Coup de poing | `fx.move.punch` | Pose d'attaque + impact compact | poing simple, rafale, aura |
| Coup de pied | `fx.move.kick` | Arc de mouvement + impact | direct, circulaire, saut |
| Tranchant / griffure | `fx.move.slash` | Arc lumineux ou trait pixelisé + impact | horizontal, vertical, croisé, multi-traits |
| Morsure | `fx.move.bite` | Fermeture stylisée + impact | morsure simple, énergie, ténèbres |
| Projectile | `fx.move.projectile` | Départ depuis l'utilisateur, trajectoire, impact | taille, vitesse, trajectoire, couleur/type |
| Rayon / faisceau | `fx.move.beam` | Charge courte + ligne/faisceau + extinction | fin/large, continu, balayage |
| Onde / impulsion | `fx.move.wave` | Expansion depuis un point ou une cible | cercle, cône, vague, pulsation |
| Explosion / détonation | `fx.move.burst` | Pré-flash facultatif + expansion + dissipation | petite/grande, centrée, zone |
| Rafale / multi-coups | `fx.move.multihit` | Répétition bornée d'un impact ou projectile | nombre et rythme fournis par le contenu autorisé, jamais déduits par le lecteur |
| Zone / piège | `fx.move.field` | Pose d'un effet sur une zone de scène | sol, côtés, emplacement ciblé |
| Onde sonore | `fx.move.sound-wave` | Anneaux, pulsations ou glyphes sonores | courte/large, directionnelle |
| Vent / air | `fx.move.wind` | Lignes de vitesse et particules légères | rafale, tourbillon, lame d'air |
| Danse / mouvement chorégraphié | `fx.move.dance` | Pose rythmée et mouvement stylisé du Pokémon | solo, duo, tour, séquence de groupe |
| Flamme / chaleur | `fx.element.fire` | Flammes pixelisées, étincelles, chaleur stylisée | jet, vague, explosion, aura |
| Eau / glace liquide | `fx.element.water` | Gouttes, jet, vague et éclaboussures | jet, bulle, vague, tourbillon |
| Électricité | `fx.element.electric` | Éclairs segmentés et arcs lumineux | arc, chaîne, rayon, impact |
| Glace / neige | `fx.element.ice` | Cristaux, givre, flocons et éclat | projectile, gel, sol glacé |
| Plante / nature | `fx.element.grass` | Feuilles, lianes, pétales et pousses | fouet, graines, pollen, enracinement |
| Terre / sable | `fx.element.ground` | Poussière, fissures et soulèvement du sol | vague de sable, secousse, projection |
| Roche | `fx.element.rock` | Fragments, éclats et retombées | projectile, chute, barrage |
| Poison / toxine | `fx.element.poison` | Bulles, gouttes ou brume stylisée non réaliste | nuage, jet, contact |
| Psy / esprit mental | `fx.element.psychic` | Anneaux, glyphes abstraits, distorsion limitée | impulsion, lévitation visuelle, lien |
| Spectre | `fx.element.ghost` | Brume, silhouettes et traînées translucides | apparition, orbite, traversée |
| Ténèbres | `fx.element.dark` | Ombre stylisée, vague sombre et éclats | sphère, onde, griffure |
| Fée | `fx.element.fairy` | Poussières lumineuses, étoiles et rubans | scintillement, rayon, cercle |
| Dragon | `fx.element.dragon` | Énergie draconique stylisée | souffle, projectile, aura |
| Insecte | `fx.element.bug` | Ailes, essaim et particules légères | essaim, piqûre, fil |
| Air / vol | `fx.element.wind-air` | Courants d'air, plumes et traînées légères ; modificateur élémentaire distinct du mouvement | courant, rafale, vortex |
| Acier | `fx.element.steel` | Éclats métalliques et reflets pixelisés | lame, projectile, armure |
| Combat / aura | `fx.element.fighting` | Énergie cinétique et aura compacte | vague, impact, charge |
| Normal / neutre | `fx.element.neutral` | Effet discret adapté au mouvement | souffle, impact, onde |
| Ombre / contenu spécial | `fx.element.shadow` | Palette dédiée et effet abstrait | aura, rayon, projectile |

Les familles élémentaires ne remplacent pas les familles de forme. Une attaque peut par exemple être classée `projectile + electric` ou `beam + fire`. L'ordre de composition est déterminé par le profil d'attaque, pas par une règle implicite du lecteur.

## 4. Familles d'impact et d'état

| Famille | Clé logique | Usage |
|---|---|---|
| Impact léger | `fx.impact.light` | Contact ou projectile faible |
| Impact lourd | `fx.impact.heavy` | Coup puissant, sans écran excessivement secoué |
| Impact énergétique | `fx.impact.energy` | Rayon, aura, projectile spécial |
| Impact élémentaire | `fx.impact.elemental` | Explosion ou impact typé |
| Blocage / protection | `fx.reaction.block` | Action bloquée/protégée confirmée |
| Raté / esquive | `fx.reaction.miss` | Action manquée, sans impact sur la cible |
| Soin | `fx.recovery.heal` | Soin effectif |
| Récupération / résurrection | `fx.recovery.revive` | Retour confirmé d'un Pokémon K.-O. |
| Hausse de statistiques | `fx.stat.up` | Référence visuelle Gen5 |
| Baisse de statistiques | `fx.stat.down` | Référence visuelle Gen5 |
| Statut appliqué | `fx.status.{statusId}.applied` | Animation liée au statut effectivement appliqué |
| Statut retiré | `fx.status.{statusId}.cleared` | Animation de retrait/guérison |
| K.-O. | `fx.pokemon.faint` | Transition de K.-O. |
| Entrée | `fx.pokemon.enter` | Apparition initiale ou remplacement |
| Retrait | `fx.pokemon.withdraw` | Rappel/retrait |
| Capacité annoncée | `fx.ability.banner` | Bandeau latéral de référence Gen8 |
| Méga-Évolution | `fx.mechanic.mega` | Séquence spéciale complète |
| Météo | `fx.environment.weather.{weatherId}` | Transition et état persistant |
| Terrain | `fx.environment.terrain.{terrainId}` | Transition et état persistant |

Les statuts et terrains doivent être associés à un identifiant de contenu stable. Les familles ci-dessus ne définissent pas les effets de gameplay.

## 5. Familles sonores

Les familles sonores décrivent des besoins de recherche et de composition, pas une banque de sons déjà disponible. Les sons individuels d'attaques doivent d'abord être recherchés dans la source Gen9 demandée. Si aucun son approprié n'est disponible ou si les droits ne sont pas validés, utiliser un son original créé pour le projet plutôt qu'un son officiel d'une autre génération présenté comme équivalent.

| Famille audio | Clé logique | Utilisation / règle |
|---|---|---|
| Départ / souffle | `sfx.move.whoosh` | Déplacement rapide, lame ou attaque physique |
| Contact léger | `sfx.impact.light` | Petit impact |
| Contact lourd | `sfx.impact.heavy` | Impact puissant, volume maîtrisé |
| Projectile lancé | `sfx.move.projectile` | Départ d'un projectile |
| Rayon / énergie | `sfx.move.beam` | Charge et/ou émission |
| Explosion | `sfx.impact.burst` | Détonation, sans répéter sur chaque cible si une seule explosion touche plusieurs cibles |
| Eau | `sfx.element.water` | Jet, vague, éclaboussure |
| Feu | `sfx.element.fire` | Flamme, souffle, combustion stylisée |
| Électricité | `sfx.element.electric` | Arc, décharge |
| Glace | `sfx.element.ice` | Cristallisation, brisure |
| Vent | `sfx.element.wind` | Rafale, souffle |
| Terre / roche | `sfx.element.ground` | Fissure, chute, poussière |
| Plante | `sfx.element.grass` | Liane, feuille, pousse |
| Poison | `sfx.element.poison` | Bulle, jet ou brume stylisée |
| Psy / spectre | `sfx.element.mind` | Pulsation, résonance abstraite |
| Soin | `sfx.recovery.heal` | Soin confirmé |
| Statistique | `sfx.stat.up` / `sfx.stat.down` | Hausse/baisse ; génération de référence sonore non fixée |
| Statut | `sfx.status.{statusId}` | Seulement si un cue distinct est utile et confirmé |
| Capacité | `sfx.ability.activation` | Annonce Gen8 si ressource identifiée et droits validés ; sinon cue original |
| Objet | `sfx.item.{itemCategory}` | Catégorie d'objet ; éviter un son par objet sans nécessité |
| Ball / capture | `sfx.capture.{phase}` | Lancer, aspiration, secousse, échec, succès |
| Météo | `sfx.environment.weather.{weatherId}` | Ambiance en boucle facultative, faible volume |
| Interface | `sfx.ui.{action}` | Sac/navigation cible Gen8, distinct des effets de combat |

Un son d'attaque Gen9 n'est pas automatiquement un son de type élémentaire. Le mapping par `moveId` reste prioritaire lorsque le son propre au mouvement existe. Les familles génériques servent de fallback ou de complément de composition.

## 6. Règles de composition et de superposition

| Couche | Contenu | Règle |
|---|---|---|
| L0 — scène | Fond de combat et ambiance persistante | Ne pas redémarrer à chaque événement mineur |
| L1 — Pokémon | Sprites, poses et transitions entrée/retrait/K.-O. | Une seule transition principale par emplacement à la fois |
| L2 — mouvement | Déplacement, projectile, rayon, onde | Attaché à l'événement d'attaque ; borné et annulable |
| L3 — impact | Flash, éclat, particules d'impact | Peut se superposer au mouvement pendant une courte fenêtre |
| L4 — feedback | Barre PV, icône, message, bannière capacité | Toujours lisible ; ne doit pas être masqué par les particules |
| L5 — ambiance | Météo, terrain et boucles audio | Persistant jusqu'à un changement autoritaire |

Règles supplémentaires :
- Les impacts de plusieurs cibles peuvent être groupés visuellement, mais chaque variation de PV reste affichée selon l'ordre autoritaire.
- Les animations de K.-O. et de retrait ne doivent pas se jouer en concurrence sur le même emplacement ; appliquer l'ordre des événements.
- Une animation de statut peut être courte et se superposer à une mise à jour de barre PV, mais pas masquer le message essentiel.
- Une capacité annoncée peut afficher son bandeau pendant que l'effet visuel secondaire commence, si la lisibilité est conservée.
- Les particules décoratives ne doivent pas masquer les sprites, les barres PV, les textes ou les indices de cible.
- Les effets persistants de météo/terrain sont mis à jour par remplacement ou transition douce, jamais empilés indéfiniment.
- Les événements doublons ne relancent ni son ni animation.

## 7. Politique de priorité, interruption et audio

Priorité visuelle suggérée (du plus prioritaire au moins prioritaire) :
1. Résultat terminal du combat et capture réussie.
2. K.-O., Méga-Évolution et changement d'emplacement.
3. Résolution d'attaque et impacts.
4. Capacité, statut, statistiques, soin et objet.
5. Météo/terrain et ambiance.
6. Décorations et particules secondaires.

Cette priorité règle seulement la présentation. Elle ne change jamais l'ordre métier. Si une séquence de priorité basse est interrompue, elle est abandonnée ou remplacée par son fallback ; aucun événement n'est supprimé du journal de combat.

Audio :
- bus séparés : `battle-music`, `battle-voice`, `battle-effects`, `battle-ambience`, `ui` ;
- sons ponctuels : limite de polyphonie et atténuation des doublons ;
- sons persistants : une seule boucle par ambiance compatible, avec fondu au changement ;
- coupure audio : tous les messages et feedbacks essentiels restent visibles ;
- aucune voix ou cri Pokémon n'est rejoué par un cue générique d'impact si le système de cris le gère déjà.

## 8. Contraintes de style et d'accessibilité

- Rendu cible : pixel art cohérent avec les proportions, palettes et rythmes DS retenus pour Sunset Arise.
- Ne pas mélanger sans revue un effet pixel-art et un effet 3D/haute définition.
- Palette, taille, opacité, durée, vitesse et quantité de particules sont bornées dans le catalogue de contenu.
- Mode réduction des animations : supprimer les secousses d'écran et particules abondantes ; conserver le résultat, l'impact essentiel et les messages.
- Mode faible performance : remplacer les couches coûteuses par un effet statique ou une transition courte.
- Les effets lumineux ne doivent pas dépendre uniquement de la couleur pour communiquer une hausse, baisse, immunité ou résultat.
- Les cues audio ne doivent pas être le seul signal d'un événement.

## 9. États d'acquisition et provenance

Chaque ressource concrète devra posséder une entrée de catalogue avec :
- identifiant stable et famille ;
- type de média et chemin relatif contrôlé ;
- auteur/source et version épinglée ;
- statut de droits et preuve/accord associé ;
- crédits et restrictions de modification/redistribution ;
- génération de référence, si pertinente ;
- état de conversion, revue visuelle, test runtime et approbation.

États admis : `not-searched`, `candidate-found`, `inventoried`, `rights-pending`, `rights-cleared-owner-reported`, `converted`, `visually-reviewed`, `runtime-tested`, `approved`.

Une autorisation rapportée par le propriétaire peut être enregistrée comme `rights-cleared-owner-reported`, avec les conditions et crédits fournis ; elle ne doit pas être présentée comme vérification indépendante. La licence d'un outil n'accorde pas les droits sur les médias extraits d'un jeu.

## 10. Hors périmètre

- Aucun nouveau type d'événement n'est ajouté au schéma v1.
- Les captures directes hors combat restent hors du catalogue de présentation des combats.
- Les animations de navigation/sac Gen8 sont répertoriées comme interface, pas comme effet de combat.
- La Téracristallisation est exclue.
- Aucune animation ni aucun son officiel ou tiers n'est copié, converti ou déclaré intégré par ce document.
- Aucun lecteur, moteur, validateur ou code d'exécution n'est implémenté.

## 11. Étapes suivantes

1. Créer la table de classification par ID d'attaque en utilisant la base de données Gen9 déjà présente.
2. Identifier les exceptions qui exigent une animation dédiée plutôt qu'une famille commune.
3. Construire le catalogue technique des ressources et dépendances, avec provenance et droits.
4. Prioriser quelques démonstrateurs originaux (projectile, rayon, contact, explosion, soin, statut) pour valider le rendu DS pixel art.
5. Définir les tests de superposition, interruption, déduplication, faible performance mobile et audio muet avant le lecteur runtime.

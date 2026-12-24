# Audit des capacités signature candidates et mécaniques personnalisées

- Pokémon Z : 17 espèces examinées
- Paradoxes Re:Union DX : 11 espèces examinées
- Référence officielle : PokeAPI CSV épinglé au commit `acf7a9d3a061c6865648e8dc6ce970ae664962fc`.
- Une capacité candidate n'est pas déclarée signature tant que son exclusivité et son implémentation n'ont pas été confirmées.

## Pokémon Z — capacités et talents personnalisés candidats

| Espèce | Talents personnalisés candidats | Capacités personnalisées candidates | Définitions présentes |
|---|---|---|---:|
| Cefireon | — | — | 0/0 |
| Maidible | — | PSICOCOLMILLO | 1/1 |
| Zippectre | — | — | 0/0 |
| Soundow | — | — | 0/0 |
| Cherrilier | PEDANTE | VINISURTIDO, ABRECAMINOS | 2/2 |
| Royaleon | REALEZA | AGUAFRIA | 1/1 |
| Gourmaus | — | DULCEFESTIN | 1/1 |
| Halcombate | — | HIJUMPKICK, ALABIS | 2/2 |
| Serdupla | — | ABRECAMINOS, BRINCO, PSICOCOLMILLO | 3/3 |
| Zanghoul | BRUTALIDAD | CHULERIA, ABRECAMINOS | 2/2 |
| Freyjynx | VOZVALQUIRIA | — | 0/0 |
| Fobeto | GRANPESADILLA, ESPANTO | CHOQUEMENTAL, ABRECAMINOS | 2/2 |
| Constellar | — | ECLIPSE | 1/1 |
| Luvourne | — | CORAZONROTO, AGUAFRIA, BRINCO, HIDROARIETE, PIRUETAHELADA, VIRAJE | 6/6 |
| Marolier | — | CORTEPETREO, FERROMAZA, FERROESPADA, ARENASARDIENTES | 4/4 |
| Sudrasil | — | PETROMAZAZO | 1/1 |
| Auretosk | AURADORADA | RENCORREPRIMIDO, LUZINFINITA | 2/2 |

Les définitions détaillées (type, catégorie, puissance, précision, PP, chance d'effet, code de fonction et description source) sont conservées dans le JSON, lorsqu'elles existent dans le catalogue `CAPACITES.json`. Les talents personnalisés sont documentés dans `TALENTS.json`.

## Re:Union DX — capacités personnalisées candidates

| Paradoxe | Talent(s) | Capacité(s) personnalisée(s) candidate(s) |
|---|---|---|
| Souffle Miracle | PROTOSYNTHESIS (talent caché : PROTOSYNTHESIS) | RUEE |
| Danse Mirage | PROTOSYNTHESIS (talent caché : PROTOSYNTHESIS) | TRAGEDIE |
| Règne Croc | PROTOSYNTHESIS (talent caché : PROTOSYNTHESIS) | CROCROYAL |
| Faufile Dard | PROTOSYNTHESIS (talent caché : PROTOSYNTHESIS) | DARDNOCIF |
| Crête Véloce | PROTOSYNTHESIS (talent caché : PROTOSYNTHESIS) | ALLEGRO |
| Génome-de-fer | QUARKDRIVE | ANNI |
| Forge-de-fer | QUARKDRIVE (talent caché : QUARKDRIVE) | CREMATION |
| Faux-de-fer | QUARKDRIVE (talent caché : QUARKDRIVE) | EXECUTION |
| Plasma-de-fer | QUARKDRIVE (talent caché : QUARKDRIVE) | OMBRE |
| Assaut-de-fer | QUARKDRIVE (talent caché : QUARKDRIVE) | ASSAUT |
| Canon-de-fer | QUARKDRIVE (talent caché : QUARKDRIVE) | ELITESHOOT |

Les onze capacités candidates détectées dans les apprentissages Re:Union sont :
- **Souffle Miracle — RUEE** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Danse Mirage — TRAGEDIE** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Règne Croc — CROCROYAL** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Faufile Dard — DARDNOCIF** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Crête Véloce — ALLEGRO** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Génome-de-fer — ANNI** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Forge-de-fer — CREMATION** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Faux-de-fer — EXECUTION** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Plasma-de-fer — OMBRE** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Assaut-de-fer — ASSAUT** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.
- **Canon-de-fer — ELITESHOOT** : nom présent dans les données d'apprentissage de `species.dat`; définition non retrouvée dans `moves.dat` lors de cette extraction.

## Effets de talents Re:Union retrouvés dans les données

- **Protosynthesis** : description source — augmente la meilleure statistique sous soleil intense.
- **Quark Drive** : description source — augmente la meilleure statistique sous Champ Électrik.
- Ces talents sont présents comme talent normal et/ou caché selon l'espèce ; ce ne sont pas des talents personnalisés propres à Re:Union.

## Réserves et suite de l'audit

- Rechercher les définitions des capacités Re:Union dans les textes français et dans les scripts/callbacks du projet source, si ces fichiers sont disponibles.
- Confirmer les effets exécutés des talents Pokémon Z personnalisés et des capacités ayant des codes de fonction spécifiques.
- Relier les CT à leurs objets/numéros : les listes de capacités compatibles sont extraites, mais une correspondance d'objet CT ne doit pas être supposée.
- Vérifier les capacités de départ, reproduction, tuteur, apprentissages de forme et compatibilité CT de chaque forme.
- Aucune capacité n'est ajoutée au jeu à ce stade ; aucun effet manquant n'est inventé.
- Gigamax est exclu.

# Inventaire des ressources Pokémon Royal — bibliothèque Interface

Date de mise à jour : 24 décembre 2026  
Source : Pokémon Royal v0.1.14  
Archive SHA-256 : `451817369816245566e28c84ad078ca8781a863e2711048f49583c56fbd3ba62`

## Rôle de la source

Pokémon Royal est la **source principale retenue pour l'interface utilisateur** de Pokémon Sunset Arise. Ce document enregistre les fichiers extraits et leurs emplacements ; il ne constitue ni une conception d'écran ni une validation de compatibilité moteur.

## Emplacements canoniques

- Staging brut extrait de `Game.rgssad` : `assets/ui/pokemon-royal/extracted-staging-rgssad/`.
- Copie correspondante dans la bibliothèque : `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging-rgssad/`.
- Le miroir bibliothèque contient **1 139 fichiers UI conservés** après retrait des 34 exclusions du dossier actif.
- Premier staging historique, conservé sans écrasement : `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging/`.
- Manifestes : `POKEMON_ROYAL_INTERFACE_MANIFEST.json` dans les dossiers de staging correspondants.

Le manifeste RGSSAD de la source déclare 1 173 fichiers. Les familles recensées sont :

| Famille source | Fichiers |
|---|---:|
| `Graphics/Animations` | 712 |
| `Graphics/Transitions` | 189 |
| `Graphics/Pictures` | 128 |
| `Graphics/Windowskins` | 111 |
| `Graphics/Icons` | 16 |
| `Fonts` | 17 |
| **Total du manifeste** | **1 173** |

Le manifeste contient aussi les chemins sources, les chemins de staging, les chemins miroirs ou d'archives de bibliothèque, les tailles et les empreintes SHA-256. Les originaux sont conservés.

## Exclusions de la sélection d'interface

Les 34 fichiers exclus ont été retirés du miroir UI actif, tout en restant présents dans l'extraction source sous `assets/ui/pokemon-royal/extracted-staging-rgssad/`. Leurs copies de bibliothèque sont conservées séparément :

- 32 ressources de fonds/bases de combat : `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-combat/extracted-staging/`.
- 2 images de titre/démarrage : `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-titre/extracted-staging/`.

Le manifeste source a été mis à jour : le champ `library_path` des 34 fichiers pointe vers leur archive respective.

Ces ressources ne doivent pas être présentées comme des composants UI actifs :

- Écran titre et démarrage : `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-titre/`.
- Fonds, bases, sols et plateformes de combat : `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-combat/`.

Les ressources graphiques de combat qui ne sont pas des fonds/sols — animations d'attaques, effets, états, commandes et panneaux d'interface — restent dans le périmètre de la bibliothèque Royal. Ne pas exclure une animation uniquement parce qu'elle est jouée pendant un combat.

## Triage et réserves

- Le triage structurel est consigné dans [TRIAGE_SEMANTIQUE_POKEMON_ROYAL.md](TRIAGE_SEMANTIQUE_POKEMON_ROYAL.md).
- Le contrôle visuel ciblé Pictures/Icons est consigné dans [AUDIT_VISUEL_PICTURES_ICONS_POKEMON_ROYAL.md](AUDIT_VISUEL_PICTURES_ICONS_POKEMON_ROYAL.md).
- L'audit comparatif avec les anciennes sources est consigné dans [AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md](AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md).

Le triage et les audits sont des repères documentaires. Ils ne demandent pas de concevoir ou d'intégrer les écrans maintenant. Les animations n'ont pas encore toutes fait l'objet d'une identification individuelle ; les correspondances de noms de fichiers ne prouvent pas à elles seules le comportement en jeu.

## Sources secondaires conservées

Galar/Montblanc et Pokémon Z ne sont plus les sources principales. Leurs fichiers et leurs inventaires restent conservés comme réserve, pour compléter uniquement un besoin UI absent de Royal. Ils ne doivent pas être supprimés ni mélangés à la sélection Royal par défaut.

## Règle de classement

La bibliothèque conserve les fichiers, les chemins, la provenance et les exclusions. Les étapes de conception des écrans, de compatibilité, de conversion et d'intégration moteur sont reportées jusqu'à la phase ultérieure de reprise dossier par dossier.


## Vérification d'intégrité du miroir — 24 décembre 2026

- Extraction source Pokémon Royal : 2 355 chemins et 1 174 blobs uniques dans les deux snapshots de staging.
- Bibliothèque : 2 284 chemins conservés et 1 139 blobs uniques dans les deux snapshots miroir.
- Les chemins présents dans les deux arbres ont des SHA identiques ; aucun chemin divergent ni fichier de destination supplémentaire n'a été détecté.
- Les 34 exclusions du périmètre UI actif sont bien archivées séparément : 32 ressources de combat et 2 images de titre/démarrage. L'archive contient 34 chemins (33 contenus uniques).
- Les 1 139 contenus uniques conservés constituent le miroir UI actif. Les deux manifestes d'extraction déclarent 1 173 entrées chacun ; les exclusions ne doivent pas être réintroduites dans le miroir actif.

**Compatibilité :** la présence et l'intégrité des ressources sont confirmées, mais le runtime n'est pas validé. L'audit technique ne trouve pas dans le dépôt les scripts consommateurs de Pokémon Royal permettant d'établir les appels, découpages, états et comportements d'écran. Aucune conversion Phaser ni intégration web/Android n'est donc déclarée. Voir AUDIT_COMPATIBILITE_TECHNIQUE_POKEMON_ROYAL.md.

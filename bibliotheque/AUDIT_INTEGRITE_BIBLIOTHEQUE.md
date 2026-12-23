> **AUDIT HISTORIQUE — ne décrit pas l'état complet actuel.** Il vérifie les seules entrées de l'ancien manifeste. Pour l'état actuel des fichiers présents, des ressources runtime et des intégrations manquantes, consulter [REGISTRE_CENTRAL_BIBLIOTHEQUE_ET_INTEGRATIONS.md](REGISTRE_CENTRAL_BIBLIOTHEQUE_ET_INTEGRATIONS.md).

# Audit d’intégrité des copies physiques de la bibliothèque

Audit comparant chaque entrée de INVENTAIRE_COPIES_PHYSIQUES.json à son fichier source et à sa copie physique. Les empreintes SHA-256 sont recalculées.

- Entrées examinées : **18368**
- Sources absentes : **0**
- Copies bibliothèque absentes : **0**
- Écarts de taille ou SHA-256 : **0**

## Répartition par rubrique

- 01_POKEMON : **5660**
- 02_PERSONNAGES : **3809**
- 03_INTERFACE : **762**
- 04_TILESETS : **214**
- 06_OBJETS : **5788**
- 07_AUDIO : **2039**
- 08_EFFETS_VISUELS : **57**
- 09_DONNEES_ET_MECANIQUES : **39**

## Racines sources absentes du mapping

- assets/reunion-dx/staging/02_PERSONNAGES_PNJ
- assets/reunion-dx/staging/04_ENVIRONNEMENT_TILESETS

## Fichiers sources absents

- Aucun.

## Copies physiques absentes

- Aucun.

## Fichiers dont le contenu diffère

- Aucun.

Le rapport JSON contient le détail complet. Cet audit vérifie la fidélité des copies inventoriées ; il ne juge pas leur qualité artistique, leur compatibilité moteur ni l’exhaustivité des ressources d’origine.

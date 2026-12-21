# Inspection visuelle locale — candidats Re:Union DX

## Objectif

Préparer une inspection réelle des PNG candidats sans republier les images dans le dépôt public. Le script génère un manifeste technique et une planche-contact uniquement dans l'espace de travail local/éphémère.

## Script ajouté

`scripts/reunion_dx/inspect_visual_candidates.py`

Il cible une liste blanche de 26 fichiers : Mega Rayquaza overworld, Mega Blastoise, boutons/symboles Mega, effets EBDX et éléments d'évolution. Il relève :
- dimensions, format, mode colorimétrique et transparence ;
- nombre de frames et durée si le format les expose ;
- taille et SHA-256 ;
- erreurs de décodage et fichiers manquants.

Il génère :
- `work/reunion-dx/reports/private-visual-inspection/VISUAL_CANDIDATES_METADATA.json`
- `work/reunion-dx/reports/private-visual-inspection/VISUAL_CANDIDATES_CONTACT_SHEET.jpg`

## Exécution

Depuis la racine du dépôt, après téléchargement et extraction sécurisée de l'archive par les scripts existants :

```bash
python -m pip install Pillow==11.1.0
python scripts/reunion_dx/inspect_visual_candidates.py
```

Le script lit `work/reunion-dx/extracted/archive_*/` et ne copie aucun asset dans les dossiers de production.

## Protection contre une publication involontaire

Ne pas ajouter les images sources, les miniatures, la planche-contact ou les données binaires extraites à un commit ou à un artifact public tant qu'une autorisation écrite/confirmée couvrant la modification et la republication de ces ressources n'est pas établie.

## État au 21 décembre 2026

- Le script est ajouté au dépôt.
- Il n'a pas encore été exécuté sur les images sources : les artifacts précédemment conservés contiennent les rapports CSV/JSON/Markdown, pas les fichiers PNG eux-mêmes.
- L'exécution nécessite donc une nouvelle récupération de l'archive MEGA dans un environnement d'exécution disposant du réseau et de Pillow.
- Aucun asset Re:Union DX n'est importé dans Sunset Arise.

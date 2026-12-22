# Fenêtres de dialogue — Interface Galar

Référence graphique : fenêtres de texte de Pokémon Épée / Bouclier, adaptées à la direction pixel art Montmoguri retenue pour Sunset Arise.

## Ressources présentes et inspection visuelle

Dossier source : `assets/ui/galar/montmoguri/graphics/text_window/`.

| Fichier | Dimensions vérifiées | Observation | Décision |
|---|---:|---|---|
| `message_box.png` | 40 × 40 px | Petit fragment graphique de cadre de dialogue, à assembler en neuf-patch/tiles selon le découpage source. | Candidat principal à conserver. |
| `name_box.png` | 40 × 24 px | Petit cartouche de nom, bordure verte et intérieur sombre. | Candidat à conserver pour afficher l'intervenant. |
| `swsh/1.png` | 24 × 24 px | Fragment graphique de la variante Sword/Shield. | À conserver comme élément de la famille ; rôle précis à confirmer dans la démo. |
| `message_box.bin` | — | Données binaires du moteur GBA source. | Ne pas charger directement dans le navigateur ou Android. |

Les trois PNG ont été ouverts et observés. Ce sont des fragments graphiques, pas une scène de dialogue complète. Le découpage, les marges, la répétition des bords et l'assemblage final doivent être vérifiés avec la démonstration Montmoguri.

## Références de démonstration et de comportement

- [Démonstrations Montmoguri — Feature Branches](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) : répertorie une démonstration « SwSh Message Box ».
- [Tutoriel officiel de pokeemerald-expansion — How to Use Namebox](https://rh-hideout.github.io/pokeemerald-expansion/tutorials/how_to_namebox.html) : documente un cartouche de nom d'intervenant, sa largeur dynamique, les noms réutilisables et son association à la fenêtre de dialogue.
- [Guide illustré Sword/Shield — exemples de dialogues](https://pdfteca.com/wp-content/uploads/2024/12/Detonado-Sword-Shield.pdf#page=58) : référence de scènes de dialogue, de noms d'intervenants et de choix.

La démonstration Montmoguri confirme l'existence d'une variante de fenêtre de message SwSh. Le tutoriel Namebox décrit des fonctions de son moteur source ; il ne prouve pas que ces comportements sont tous fournis par les trois PNG ni qu'ils sont déjà portés dans Sunset Arise.

## Structure fonctionnelle à prévoir dans Sunset Arise

- Fenêtre de texte qui s'adapte à la longueur du texte français et aux différentes tailles d'écran.
- Cartouche de nom facultatif, affiché uniquement lorsqu'un intervenant doit être identifié.
- Texte progressif avec indicateur de suite et possibilité d'accélérer/terminer l'affichage.
- Choix de réponse lorsque le scénario en demande, avec surbrillance claire de l'option active.
- États distincts : dialogue en cours, attente de validation, choix ouvert, fermeture.
- Navigation clavier/manette et commandes tactiles ; les zones de validation doivent être plus grandes que les fragments pixelisés.
- Gestion des textes longs, accents français, apostrophes, ponctuation et retours à la ligne sans déformer le cadre.

Ces comportements sont des exigences de conception pour le jeu, pas des fonctions déjà livrées par les ressources graphiques.

## Compatibilité navigateur / Android

- Conserver le rendu pixel-perfect : agrandissement entier si possible, sans interpolation floue.
- Reconstruire le cadre à partir du PNG avec un découpage documenté ; ne pas étirer le fragment brut sur toute la largeur.
- Refaire le texte et les choix comme éléments dynamiques du jeu.
- Ne pas dépendre des données `.bin` GBA ; convertir ou reconstruire uniquement après identification de leur rôle.
- Tester le contraste et la lisibilité en orientation et largeur mobile.

## Statut

**3 PNG inspectés visuellement ; 1 BIN recensé et exclu du chargement direct ; démonstration Montmoguri et tutoriel de namebox identifiés.** Les dimensions et apparences des fragments sont relevées, mais l'assemblage complet, les états interactifs et la compatibilité web/Android ne sont pas validés.
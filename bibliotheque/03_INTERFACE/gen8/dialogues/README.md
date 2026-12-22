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

## Mise à jour — vérification de la démonstration Montmoguri

La page de démonstration Team Aqua / Montblanc répertorie une image nommée « SwSh Message Box » :
- [Galerie des branches Montmoguri — démonstration Message Box](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches)

Le lien direct de la pièce jointe a été identifié, mais le lecteur et la récupération de la pièce jointe ont renvoyé une erreur d'accès pendant le contrôle. **La capture n'est donc pas déclarée inspectée visuellement.** Les observations de cette fiche restent limitées aux trois PNG locaux déjà ouverts et à la documentation textuelle du namebox.

### Adaptation tactile et responsive à prévoir

- La zone de dialogue doit rester lisible sur toute la largeur utile, sans étirer directement le fragment PNG.
- Le toucher sur la fenêtre peut faire avancer le texte ou terminer son affichage ; une commande explicite doit rester disponible pour éviter les validations accidentelles.
- Les choix de réponse doivent être présentés comme des lignes/boutons suffisamment hauts pour le doigt, avec une option clairement sélectionnée.
- Le cartouche du nom doit s'adapter à la longueur du nom sans recouvrir le texte ni déformer les pixels.
- Les textes français doivent gérer accents, apostrophes, ponctuation, retours à la ligne et noms longs.
- Prévoir une zone sûre au-dessus des commandes système et des bords de l'écran ; le dialogue ne doit pas masquer les informations essentielles du jeu.
- Les interactions doivent fonctionner au tactile, au clavier et à la manette, avec des états de focus et de validation cohérents.

**Statut actualisé :** 3 PNG locaux inspectés ; 1 BIN exclu du chargement direct ; démonstration identifiée mais capture inaccessible pendant ce contrôle ; spécification tactile ajoutée. L'assemblage complet et le portage web/Android restent non validés.

## Inspection visuelle complémentaire — variante de fenêtre SwSh

Le fichier `assets/ui/galar/montmoguri/graphics/text_window/swsh/1.png` a été récupéré depuis le dépôt et ouvert individuellement. L'aperçu montre un petit fragment carré clair, aux coins arrondis, sur fond transparent (dimension déjà relevée dans l'inventaire : 24 × 24 px).

Cette apparence seule ne permet pas d'identifier s'il s'agit d'un état, d'un coin, d'un remplissage ou d'un autre élément de composition. Il est conservé comme fragment de la famille SwSh, sans fonction assignée. Il faudra le comparer à la démonstration Message Box et déterminer son rôle dans l'assemblage avant toute intégration.

**Statut actualisé :** les trois PNG du dossier text_window (message_box.png, name_box.png et swsh/1.png) ont été ouverts visuellement. Le fichier BIN reste exclu du chargement direct. La démonstration complète n'a toujours pas été récupérée ; assemblage et comportement restent non validés.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.

# Préparation — migration de l'interface vers Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : extraction réalisée avec succès ; audit comparatif publié ; remplacement non effectué (en attente de sélection visuelle des candidats).

## 1. Source identifiée

Le projet visé est **Pokémon Royal**, le demake de Pokémon Épée/Bouclier en pixel art de génération 5 créé par **Skyflyer (Sky Fangames)**.

- Page de présentation du créateur : https://skyfangames.blogspot.com/2024/01/pokemon-royal.html
- FAQ du créateur : https://skyfangames.blogspot.com/p/faq.html
- Page de contact / présentation : https://skyfangames.blogspot.com/2024/01/sobre-mi.html
- Ko-fi du créateur : https://ko-fi.com/sky_fangames
- Compte de projet indiqué par le créateur : https://twitter.com/Sky_fangames
- Discord communautaire indiqué sur le site du créateur : https://discord.com/invite/eecR5WvDQ

Attention : `pokemonroyal.com` est présenté comme un site fan-made d'information et non comme le site officiel du créateur. La référence primaire retenue est Sky Fangames.

La page du créateur présente Pokémon Royal comme un demake d'Épée/Bouclier avec des graphismes de cinquième génération. L’utilisateur confirme avoir obtenu directement l’autorisation du créateur pour utiliser les ressources du projet. Cette confirmation est consignée comme déclaration de l’utilisateur ; le workflow ne demande pas de justificatif.

## 2. Interface actuellement présente dans Sunset Arise

La bibliothèque actuelle est une combinaison de deux sources, et non un pack unique :

1. **Base Galar / Montmoguri (pack Montblanc)**  
   `assets/ui/galar/montmoguri/`  
   La sélection répertoriée couvre notamment le sac, l'équipe, le PC/stockage, le résumé Pokémon, les fenêtres/dialogues, les types, les chiffres et le popup de carte.

2. **Compléments Pokémon Z**  
   Source : `assets/pokemon-z/interface/`  
   Copie de travail : `assets/ui/sunset-arise/complements/pokemon-z/`  
   Les compléments actuellement assemblés couvrent des fragments de combat, le menu Pause, un fond de menu Pokédex, des fenêtres et des transitions.

Références internes déjà présentes :
- `bibliotheque/03_INTERFACE/CLOTURE_SELECTION_INTERFACE_GALAR.md`
- `bibliotheque/03_INTERFACE/INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md`
- `bibliotheque/03_INTERFACE/ASSEMBLAGE_COMPLEMENTS_POKEMON_Z.md`
- `bibliotheque/03_INTERFACE/AUDIT_FONCTIONNEL_GALAR_VS_POKEMON_Z.md`

Le registre actuel dénombre 122 ressources Galar/Montmoguri et 595 ressources Pokémon Z classées (717 au total dans cet inventaire). Ce sont des ressources de bibliothèque, pas 717 écrans terminés.

## 3. Périmètre de récupération Pokémon Royal

Le workflow extrait en candidats les répertoires d'interface du projet RPG Maker XP / Pokémon Essentials, lorsqu'ils sont présents dans l'archive :

- `Graphics/Pictures/**` : menus, sac, écrans, panneaux, fonds, cadres, fenêtres, icônes et composants d'écran.
- `Graphics/Windowskins/**` : cadres de dialogue et fenêtres.
- `Graphics/Transitions/**` : transitions d'écran et de combat.
- `Graphics/Icons/**` : icônes d'interface.
- `Graphics/Animations/**` : animations graphiques pouvant servir à des effets d'interface ; à classer ensuite par usage.
- `Fonts/**` : polices livrées avec le projet.

Les sous-dossiers et noms d'origine sont préservés. Le workflow ne prend pas les cartes, tilesets, personnages, Pokémon, battlers, scripts, données de jeu, sauvegardes ou exécutables. Il ne télécharge ni ne copie le jeu complet dans le dépôt.

### Écrans/familles à couvrir si Royal les fournit

- Menu principal en jeu / menu Pause et navigation.
- Sac : fonds, poches, catégories, liste d'objets, curseurs, quantités, descriptions, monnaie et boutons.
- Équipe Pokémon : liste des six membres, états, sélection, actions et objets tenus.
- Résumé Pokémon : pages informations, statistiques, capacités, types, talents, objets, rubans/marques si présents.
- PC / boîtes : fond, cases, sélection, déplacements, informations, fonds de boîtes.
- Pokédex : liste, filtres, fiche espèce, navigation et indicateurs.
- Combat : commandes, choix des capacités, panneaux joueur/adversaire, PV/EXP, statuts, messages, sélecteurs et éléments de fin de combat.
- Dialogues, choix, notifications et fenêtres contextuelles.
- Carte, carte du dresseur/profil, journal/quête si présents.
- Sauvegarde/chargement, options/paramètres et contrôles.
- Boutique, centre Pokémon, échanges et autres écrans de services s'ils existent.
- Écrans de chargement réutilisables, si présents. **L’écran titre / écran de démarrage de Pokémon Royal est exclu.**
- Icônes et effets d'interface communs.

Cette liste est une grille de couverture, pas l'affirmation que chaque écran existe dans l'archive. Le contenu réel sera établi à partir du manifeste après extraction.

## 4. Workflow préparé

Fichier :
`.github/workflows/stage-pokemon-royal-interface.yml`

Déclenchement manuel (Actions > Stage Pokemon Royal interface resources). Une seule entrée obligatoire :
- le lien HTTPS de la page MediaFire fournie ou un lien direct vers l'archive ZIP.

Le workflow récupère le lien direct depuis la page MediaFire lorsque nécessaire. Il télécharge ensuite l'archive sur le serveur GitHub Actions, vérifie que le ZIP est valide et calcule automatiquement son SHA-256.

Le workflow :
1. résout le lien de téléchargement MediaFire si une page est fournie, puis télécharge l'archive ZIP sur le serveur GitHub Actions ;
2. vérifie l'intégrité structurelle du ZIP et calcule automatiquement son SHA-256 ;
3. n'extrait que les répertoires graphiques listés ci-dessus ;
4. bloque les chemins ZIP dangereux et les doublons, et exclut l’écran titre/démarrage ;
5. conserve l'arborescence d'origine ;
6. crée un manifeste avec provenance, tailles et SHA-256 de chaque fichier, ainsi que l'empreinte de l'archive ;
7. crée une copie miroir dans la bibliothèque ;
8. vérifie l'identité SHA-256 entre les deux copies ;
9. commit uniquement les nouveaux fichiers de staging.

Dossiers de staging :
- `assets/ui/pokemon-royal/staging/`
- `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/staging/`

Le workflow refuse d'écraser un staging déjà existant. Il ne modifie et ne supprime aucun fichier de `assets/ui/galar/montmoguri/`, `assets/ui/sunset-arise/complements/pokemon-z/` ou `assets/pokemon-z/interface/`.

## 5. Conditions préalables

Le lien MediaFire fourni par l’utilisateur suffit désormais comme unique entrée. Le SHA-256 est calculé automatiquement après téléchargement sur le serveur GitHub Actions ; l'utilisateur n'a pas besoin de posséder le ZIP ni de le télécharger sur son téléphone.

L’autorisation d’utilisation a été confirmée par l’utilisateur ; aucune vérification supplémentaire de droits n’est demandée dans le workflow.

## 6. Règle de remplacement

Le premier import est un **staging uniquement**. Aucun remplacement automatique n'est permis.

Après import autorisé, le manifeste permettra d'établir quelles catégories Royal fournit réellement. Les anciennes ressources Galar/Montmoguri et Pokémon Z resteront intactes jusqu'à ce que :
- les familles d'interface soient couvertes ;
- les fichiers soient identifiés comme ressources d'interface et non comme illustrations de jeu hors périmètre ;
- les doublons et fichiers manquants soient recensés ;
- l'utilisateur valide le remplacement.

La promotion éventuelle se fera dans une étape séparée, avec conservation des sources et sans suppression irréversible. Les ressources Royal seront des candidates de style et de contenu ; leur intégration au moteur et leur adaptation tactile/web/Android resteront des travaux distincts.

## 7. Historique

- Workflow préparé : `.github/workflows/stage-pokemon-royal-interface.yml`
- Workflow mis à jour : une seule entrée (lien MediaFire ou URL directe ZIP), SHA-256 calculé automatiquement.
- Premier staging : en attente du lancement manuel par l'utilisateur.
- Remplacement de l'interface existante : non commencé.


## 8. Mise à jour après extraction — 23 décembre 2026

Le run `51400695520` a été vérifié : toutes les étapes ont réussi. Le manifeste contient 1 173 fichiers (712 animations, 189 transitions, 128 Pictures, 111 Windowskins, 16 icônes et 17 polices). Les ressources sont présentes dans `assets/ui/pokemon-royal/extracted-staging/` et dans la copie miroir de la bibliothèque.

Le rapport comparatif est désormais disponible :
`bibliotheque/03_INTERFACE/AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md`

Conclusion : Royal ne fournit pas, sur la seule base des familles et noms présents, un remplacement complet des menus Galar de sac, équipe, PC et résumé. Les familles prioritaires à comparer visuellement sont les Windowskins et les Transitions. Les Pictures nécessitent un tri fonctionnel fichier par fichier. Les 712 animations sont principalement des animations d'attaques/effets et ne doivent pas être assimilées à des composants de menu.

Les anciennes ressources Galar/Montmoguri et les compléments Pokémon Z restent intacts. La prochaine étape est la sélection visuelle documentée, puis une promotion séparée avec possibilité de retour arrière.

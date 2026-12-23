# Préparation — migration de l'interface vers Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : workflow de staging préparé ; import non lancé ; remplacement non autorisé/non effectué.

## 1. Source identifiée

Le projet visé est **Pokémon Royal**, le demake de Pokémon Épée/Bouclier en pixel art de génération 5 créé par **Skyflyer (Sky Fangames)**.

- Page de présentation du créateur : https://skyfangames.blogspot.com/2024/01/pokemon-royal.html
- FAQ du créateur : https://skyfangames.blogspot.com/p/faq.html
- Page de contact / présentation : https://skyfangames.blogspot.com/2024/01/sobre-mi.html
- Ko-fi du créateur : https://ko-fi.com/sky_fangames
- Compte de projet indiqué par le créateur : https://twitter.com/Sky_fangames
- Discord communautaire indiqué sur le site du créateur : https://discord.com/invite/eecR5WvDQ

Attention : `pokemonroyal.com` est présenté comme un site fan-made d'information et non comme le site officiel du créateur. La référence primaire retenue est Sky Fangames.

La page du créateur présente Pokémon Royal comme un demake d'Épée/Bouclier avec des graphismes de cinquième génération. La FAQ autorise explicitement la création et la publication de contenus vidéo sur le jeu, mais cette autorisation ne vaut pas autorisation de copier, modifier, republier ou distribuer ses fichiers graphiques.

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
- Écran titre, démarrage et écrans de chargement.
- Icônes et effets d'interface communs.

Cette liste est une grille de couverture, pas l'affirmation que chaque écran existe dans l'archive. Le contenu réel sera établi à partir du manifeste après extraction.

## 4. Workflow préparé

Fichier :
`.github/workflows/stage-pokemon-royal-interface.yml`

Déclenchement manuel (Actions > Stage Pokemon Royal interface resources). Entrées obligatoires :
- URL HTTPS directe vers l'archive ZIP ;
- SHA-256 exact de l'archive ;
- confirmation explicite `YES` que les droits de copie, modification et republication ont été accordés ;
- référence de la preuve d'autorisation.

Le workflow :
1. télécharge l'archive ZIP et vérifie son SHA-256 ;
2. n'extrait que les répertoires graphiques listés ci-dessus ;
3. bloque les chemins ZIP dangereux et les doublons ;
4. conserve l'arborescence d'origine ;
5. crée un manifeste avec provenance, tailles et SHA-256 de chaque fichier ;
6. crée une copie miroir dans la bibliothèque ;
7. vérifie l'identité SHA-256 entre les deux copies ;
8. commit uniquement les nouveaux fichiers de staging.

Dossiers de staging :
- `assets/ui/pokemon-royal/staging/`
- `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/staging/`

Le workflow refuse d'écraser un staging déjà existant. Il ne modifie et ne supprime aucun fichier de `assets/ui/galar/montmoguri/`, `assets/ui/sunset-arise/complements/pokemon-z/` ou `assets/pokemon-z/interface/`.

## 5. Conditions préalables non remplies

**Ne pas lancer le workflow pour le moment.**

Il manque encore :
1. une autorisation explicite de Skyflyer couvrant l'extraction des ressources du jeu, leur modification/conversion éventuelle, leur republication dans un dépôt GitHub public et leur inclusion dans les builds navigateur/Android ;
2. l'URL directe et exploitable de l'archive ZIP officielle ;
3. le SHA-256 de cette archive.

Une autorisation de faire des vidéos, un statut non commercial du fangame, ou la possibilité de télécharger le jeu ne remplacent pas cette autorisation de redistribution des assets.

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
- Premier staging : en attente des droits et de l'archive.
- Remplacement de l'interface existante : non commencé.

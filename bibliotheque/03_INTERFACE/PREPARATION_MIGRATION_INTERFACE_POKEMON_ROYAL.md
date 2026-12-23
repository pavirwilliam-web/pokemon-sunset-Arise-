# Préparation — migration de l'interface vers Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : périmètre utilisateur confirmé le 23 décembre 2026 ; staging de 1 173 fichiers disponible mais incomplet ; extraction complète à relancer avec une URL ZIP valide avant remplacement effectif.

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

**Décision mise à jour du propriétaire : récupérer toutes les interfaces Royal, sauf l'écran titre/démarrage et les battlegrounds/fonds et sols de combat.** Les battlegrounds et sols restent fournis par Pokémon Réunion (Re:Union DX) et Pokémon Z. Tous les autres écrans et composants UI Royal sont dans le périmètre : combat UI (commandes, panneaux, PV/EXP, statuts, messages, choix de capacités), équipe, résumé, PC, sac, Pokédex, menus, dialogues, sauvegarde, options, services, échanges, etc. Le document dédié `DECISION_MIGRATION_INTERFACE_POKEMON_ROYAL.md` fait foi.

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

## 7. Historique de l'extraction

- Workflow : `.github/workflows/stage-pokemon-royal-interface.yml`
- Run : `51400695520`, toutes les étapes réussies.
- Manifeste : 1 173 fichiers (712 animations, 189 transitions, 128 Pictures, 111 Windowskins, 16 icônes et 17 polices).
- Staging : `assets/ui/pokemon-royal/extracted-staging/`
- Copie miroir : `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging/`
- Rapport comparatif : `bibliotheque/03_INTERFACE/AUDIT_COMPARATIF_POKEMON_ROYAL_VS_INTERFACE_ACTIVE.md`

Conclusion du premier audit : le staging de 1 173 fichiers ne permet pas de conclure que Royal ne contient pas les interfaces de sac, équipe, PC, résumé ou combat. Il est seulement incomplet au regard du périmètre demandé. Il faut réextraire/inspecter la source complète `Game.rgssad` avant de décider qu'un écran est absent.

## 8. Audit visuel des Windowskins et Transitions — 23 décembre 2026

Le contrôle visuel automatisé a été exécuté par le workflow `.github/workflows/pokemon-royal-ui-visual-audit.yml` (run `51413374066`, succès). Script : `scripts/interface/build_pokemon_royal_ui_visual_audit.py`.

Artefact GitHub Actions : `pokemon-royal-ui-visual-audit` (300 images auditées, 2,85 Mo). Les planches de contact ont été examinées visuellement. Le contrôle a vérifié dimensions, tailles et SHA-256 par rapport au manifeste :

- 111/111 Windowskins : statut OK.
- 189/189 Transitions : statut OK.
- 300/300 fichiers : aucune divergence de taille ou d'empreinte (0 mismatch).

### 8.1 Windowskins — contenu visuellement confirmé

La famille contient plusieurs ensembles distincts, pas un seul thème homogène :
- fenêtres de base et variantes : `Window.png`, `Windowskin.png`, `001-Blue01.png` ;
- nombreux cadres de choix `choice*.png` ;
- variantes de dialogues par générations/styles : `speech dp*`, `speech hgss*`, `speech pl*`, ainsi que `speech em.png`, `speech frlg.png`, `speech rs.png` ;
- éléments complémentaires : `pause_arrow.png`, `shout.png`, `sign hgss*`, `signskin.png`, `goldskin.png`, et petits skins techniques/transparents.

Les planches confirment que les fichiers sont de petits composants graphiques, principalement des fenêtres 96×48, choix 48×48 et skins plus grands 192×128 / 128×128. Ils sont des candidats réalistes pour le style des dialogues, fenêtres et sélecteurs, mais ils ne constituent pas à eux seuls des écrans complets. Les variantes DP/HGSS/Platine/Émeraude/Rubis-Saphir ne doivent pas être mélangées sans définir un thème cohérent. Aucune variante n'est encore validée comme remplacement final.

### 8.2 Transitions — contenu visuellement confirmé

La famille comprend bien quelques masques/transitions génériques et de combat (par exemple `021-Normal01.png`, `022-Normal02.png`, `Battle.png`, `battle1.png` à `battle4.png`, masques noirs géométriques et motifs hexagonaux). Elle comprend aussi une quantité importante de ressources qui ne sont pas des transitions génériques : fonds et logos de Ligue, fonds de combats de dresseurs, écrans VS, portraits/personnages de dresseurs, badges, barres VS et effets associés.

Les éléments Ligue / VS / portraits sont spécifiques à des présentations et personnages de Pokémon Royal. Ils ne remplacent pas les transitions génériques de Sunset Arise sans adaptation. Les masques génériques sont des candidats à tester dans le moteur, mais leurs dimensions (souvent 640×440) et leur format doivent être comparés à l'implémentation actuelle avant tout branchement.

### 8.3 Décision après inspection

**Aucun fichier actif n'a été remplacé.** L'audit visuel identifie des candidats, mais ne prouve pas leur compatibilité technique avec les écrans et le code actuellement utilisés.

Prochaine étape recommandée :
1. auditer les 128 `Graphics/Pictures` et les 16 `Graphics/Icons` par planches de contact et classification fonctionnelle ;
2. comparer les dimensions/formats des Windowskins et masques Royal avec les ressources actuellement appelées par le code ;
3. sélectionner un seul ensemble cohérent de fenêtres/dialogues et de curseurs ;
4. préparer une migration séparée avec sauvegarde des fichiers Galar/Pokémon Z, manifeste de remplacement et procédure de rollback ;
5. ne promouvoir les fichiers qu'après validation visuelle et test d'affichage.

Les répertoires actifs `assets/ui/galar/montmoguri/` et `assets/ui/sunset-arise/complements/pokemon-z/` restent intacts. Le staging Royal, le manifeste, les planches et les rapports sont conservés.


## 9. Décision de remplacement — 23 décembre 2026

Pokémon Royal est désormais la source principale pour toutes les interfaces utilisateur du jeu, sauf l'écran titre/démarrage et les battlegrounds (fonds et sols de combat). Les ressources de battlegrounds et de sols restent issues de Pokémon Réunion et Pokémon Z. Les interfaces Galar/Montmoguri et les composants UI Pokémon Z correspondants doivent être remplacés dans la sélection active par les composants Royal lorsque leur présence est confirmée. Les originaux historiques restent conservés pour provenance et retour arrière.

**Blocage actuel :** l'URL MediaFire précédemment enregistrée a expiré et renvoie du HTML au lieu du ZIP. Le staging actuel (1 173 fichiers) ne suffit pas à couvrir ni à exclure toutes les familles d'écran. Il n'y a donc pas encore eu de remplacement binaire complet. Il faut une URL ZIP v0.1.14 valide pour relancer le workflow, extraire l'intégralité des ressources UI autorisées, produire le manifeste exhaustif, puis effectuer les remplacements de sélection. Ne pas déclarer les écrans comme absents avant cette réextraction.


## 10. Classement physique et synchronisation centrale

Le premier staging de 1 173 ressources est conservé comme source de travail. Le script central `scripts/library/sync_library_files.py` prend désormais en charge `assets/ui/pokemon-royal/extracted-staging/` et classe chaque fichier selon son rôle :

- candidats UI dans `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging/` ;
- fonds, sols et plateformes de combat explicitement exclus dans `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-combat/extracted-staging/`.

Lors de cette reclassification, une ancienne copie miroir n'est retirée de son ancien emplacement qu'après copie et vérification SHA-256 à la nouvelle destination. Les originaux sous `assets/` ne sont jamais déplacés ni supprimés. Le manifeste général indique la classification de chaque fichier Royal.

Le workflow de synchronisation lance maintenant l'audit d'intégrité après la copie. Il vérifie la présence des sources, des copies et l'identité des empreintes SHA-256. Cela corrige l'absence de Royal dans l'inventaire général, sans pour autant certifier que le staging initial couvre tous les écrans du jeu.


## 11. Extension de l'exclusion titre / démarrage

La règle de classement du miroir bibliothèque reconnaît aussi les noms `Titulo` et `InicioVideo`, en plus des noms `title` / `titlescreen`. Les fichiers `Titulo.PNG` et `InicioVideo.PNG` sont archivés sous `bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-titre/`. Les originaux du staging ne sont pas modifiés.

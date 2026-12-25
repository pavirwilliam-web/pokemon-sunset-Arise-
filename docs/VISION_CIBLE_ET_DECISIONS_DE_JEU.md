# Vision cible et décisions de jeu — Pokémon Sunset Arise

Ce document rassemble les choix de conception connus au moment de la mise en pause. Les décisions encore incertaines sont signalées. Le scénario original appartient au propriétaire : il doit être récupéré depuis sa source et intégré, pas réécrit par un outil.

## 1. Type de jeu visé

Pokémon Sunset Arise doit être une aventure Pokémon classique, scénarisée, non roguelike, avec une progression durable et une vraie région à explorer. Ce n'est pas une simple démo de combat, un simulateur isolé ou une collection de tests techniques.

Ordre de plateforme souhaité :
1. jeu navigateur, utilisable sur mobile ;
2. application Android/APK ;
3. version Windows facultative.

À terme, progression liée à un compte pour retrouver sa sauvegarde d'un appareil à l'autre. Les combats et échanges en ligne sont souhaités dans la version navigateur. Pour l'APK, le propriétaire a évoqué un mode local hébergé en Wi-Fi et éventuellement Bluetooth. Une présence partagée dans un monde virtuel est souhaitée, tout en conservant des histoires et interactions individuelles : un joueur ne doit pas modifier directement le scénario de l'autre.

## 2. Direction artistique

- Référence principale du projet : Pokémon Rouge/Bleu pour l'identité visuelle générale et le logo.
- Jeu en pixel-art vu de dessus.
- Pour les personnages humains et dresseurs : priorité aux sprites de style Nintendo DS, notamment HGSS et Pokémon Noir/Blanc.
- Les Pokémon doivent être de vrais sprites issus des ressources sélectionnées, pas des cercles, lettres ou silhouettes de remplacement.
- Les Pokémon doivent pouvoir être visibles et se déplacer librement sur la carte, avec des comportements simples et lisibles.
- L'interface de sac/menu peut s'inspirer du style Galar / Sword & Shield et des ressources Montblanc autorisées selon les conditions à vérifier.
- L'interface de combat de référence est Pokémon Royal ; ne pas confondre cette référence visuelle avec une ressource déjà intégrée ou libre de droits.
- Aucun rendu 3D ou changement de direction artistique ne doit être décidé par défaut.

## 3. Règles générales Pokémon

- Base de règles : logique Pokémon moderne (Gen 9) lorsque les mécaniques sont applicables ; utiliser les références DS pour la présentation et les contraintes techniques.
- Pas de Téracristallisation.
- Méga-Évolution prévue, avec Méga-Anneau obtenu plus tard et Méga-Gemmes cachées ou gagnées en quêtes / combats importants.
- Réversion Primale à étudier et documenter.
- Mécaniques originales éventuelles séparées et configurables si possible.
- Pas de capture critique de génération récente.
- Les objets utilisés en combat consomment l'action du Pokémon actif.

## 4. Exploration et monde

- Structure principale autour d'une île et de cinq biomes principaux.
- Documenter aussi les environnements secondaires disponibles dans la bibliothèque comme réserves potentielles, notamment pour des zones secrètes et des fissures dimensionnelles.
- Références d'exploration : placement, collisions, portes, interactions et transitions de Pokémon Noir 2 / Blanc 2.
- Cycle jour/nuit basé sur le temps écoulé.
- Météo par zone : pluie, soleil, neige, orage, tempête de sable et brouillard.
- Pokémon visibles avec comportements de base : déplacement libre, repos, fuite ou approche, réaction au joueur, regroupement. Pas de comportement territorial/protecteur dans la base initiale.
- Surf prévu plus tard.
- Apparitions massives comme événements environnementaux aléatoires.

## 5. Combats, arènes et adversaires

- Combats au tour par tour, avec présentation lisible de chaque action et réponse adverse.
- IA ennemie ambitieuse, avec Run & Bun comme référence de difficulté/prise de décision ; ne pas prétendre que cette IA est déjà implémentée.
- « Prima Arena » correspond à une arène / épreuve majeure ; ordre des épreuves flexible.
- Chaque Prima Arena possède six Pokémon.
- Trois Prima Arenas utilisent des combats doubles.
- Une épreuve est un combat 3 contre 3 : le joueur apporte six Pokémon, trois sont sélectionnés aléatoirement.
- Les autres suivent le format standard.
- Règle de niveau des cinq premiers Pokémon du champion : les notes historiques ne fixent pas de façon cohérente la valeur exacte du bonus. Le dernier Pokémon est noté à +3 niveaux dans la dernière formulation. À arbitrer avant implémentation.
- Pokémon Dominants : niveau = niveau du plus haut Pokémon du joueur + 10 + rang du Dominant.
- Dominants non capturables ; Poké Balls bloquées ; pas d'objets de soin ; immunité aux altérations majeures de statut ; à 50 % de PV, augmentation de statistiques une seule fois (statistiques exactes à définir).
- Un allié peut être présent au début du combat Dominant si le scénario le prévoit.

## 6. Capture, expérience et entraînement

- Capture directe d'un Pokémon visible sans lancer obligatoirement un combat.
- Chance de capture basée sur niveau de Ball, niveau du Pokémon et difficulté de capture ; pas de modificateur de PV/statut dans la formule directe décidée.
- Parfum : bonus temporaire de capture directe, durée exprimée en pas.
- Apparitions massives : déclenchement aléatoire sur une île, une espèce par événement, durée envisagée de 7 minutes, jusqu'à 12 individus simultanés, remplacement environ 15 secondes après une capture si le groupe est sous le plafond. Ces paramètres restent à rapprocher du fichier cloud externe des apparitions.
- Multi Exp : objet courant activable/désactivable dans le sac. Pokémon actif reçoit 100 % de l'expérience ; les cinq Pokémon non combattants se partagent une part équivalente à 60 % de cette quantité selon la règle décidée.
- EV : gagnés uniquement par les Pokémon ayant participé au combat, pas les réservistes restés à l'écart.
- Objets stratégiques et entraînement compétitif importants en fin de jeu.

## 7. Économie et progression compétitive

- « Mew Caf » : boutique personnelle du protagoniste obtenue plus tard.
- Recrutement d'environ cinq PNJ contre Poképièces et objets requis.
- Services envisagés : PC, maître des capacités, boutique de CT, objets d'augmentation/réduction des EV, objets compétitifs (Orbe Vie, Ceinture Force, objets Choix, Restes, Baie Sitrus, etc.), objets Pouvoir.
- « Mew Cap » est un objet distinct qui fixe les six IV à 31 ; rare récompense de scénario, pas vente ordinaire.
- Possibilité d'un PNJ d'échange avec Métamorph étranger / Pokémon étrangers à préciser.
- Le jeu doit permettre la construction d'équipes stratégiques après l'histoire principale.

## 8. Ce qui manque avant un jeu complet

- Récupérer la bible du scénario et les documents régionaux originaux du propriétaire.
- Récupérer le fichier cloud des paramètres d'apparition des Pokémon.
- Terminer le Pokédex régional et la liste des espèces/formes retenues.
- Finaliser les données des espèces personnalisées Pokémon Z et des Paradoxes Re:Union DX (stats, types, talents et effets, capacités, évolutions, formes, CT, sprites, animations et règles).
- Choisir le moteur sur ordinateur après un essai d'import réaliste ; aucune technologie n'est choisie par ce document.
- Convertir les ressources sélectionnées au format du moteur et établir un projet jouable propre.
- Construire cartes, collisions, événements, PNJ, dialogues, quêtes, boutiques, combats, captures, sauvegardes et progression.
- Implémenter les systèmes de compte, synchronisation, échanges/batailles en ligne et présence partagée seulement après le socle local stable.
- Faire des tests réels sur PC puis mobile ; distinguer systématiquement « documenté », « importé », « exécuté » et « testé par le propriétaire ».

## 9. État de cette passation

Ce document est une synthèse des décisions mémorisées et des informations visibles dans le dépôt. Il n'est pas une validation de tous les détails. Les éléments marqués « à arbitrer », « envisagé » ou « à vérifier » ne doivent pas être transformés en règles définitives sans décision du propriétaire.

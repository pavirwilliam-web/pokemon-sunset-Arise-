# Registre des fonctionnalités — Pokémon Sunset Arise

Date de mise à jour : 23 décembre 2026  
Statut : document de référence évolutif pour les fonctionnalités décidées, retenues pour conception ou encore à préciser.  
Périmètre : conception du jeu ; ce document ne signifie pas que les systèmes sont déjà programmés.

## Légende des statuts

- **Décidé** : règle ou intention explicitement validée par le propriétaire.
- **À concevoir** : fonctionnalité retenue, dont l'expérience et/ou l'architecture doivent encore être détaillées.
- **À préciser** : idée évoquée, mais certains paramètres restent à décider.
- **Plus tard** : fonctionnalité prévue pour une phase ultérieure, sans bloquer les travaux actuels.

## 1. Exploration et déplacements

### 1.1 Déplacement terrestre et monde vivant
- **Décidé** — Exploration en vue de dessus, en pixel art, avec une présentation inspirée des jeux Pokémon DS.
- **Décidé** — Les transitions, collisions, portes et interactions de zones doivent privilégier les références de Pokémon Noir 2 / Blanc 2.
- **Décidé** — Cycle jour/nuit fondé sur le temps écoulé.
- **Décidé** — Météo par zone : pluie, soleil, neige, orage, tempête de sable et brouillard.
- **Décidé** — Pokémon visibles dans le monde : déplacements libres, repos, fuite ou approche, réactions et regroupements. Pas de comportement territorial/protecteur dans le socle initial.
- **À concevoir** — Surf et autres déplacements spéciaux lorsqu'ils seront traités dans la conception des zones.
- **Décidé** — Les épidémies / apparitions massives sont des événements environnementaux, pas de simples rencontres aléatoires de combat.

### 1.2 Vol libre (nouvelle fonctionnalité)
- **À concevoir — fonctionnalité retenue** : vol aérien pilotable inspiré du Vol plané de Pokémon Rubis Oméga / Saphir Alpha, adapté à la 2D pixel art et au moteur Phaser.
- Le joueur chevauche un Pokémon volant et dirige réellement son déplacement ; ce n'est pas une sélection de destination suivie d'une téléportation.
- Déplacement aérien dans huit directions, caméra qui accompagne le joueur et paysage qui défile.
- Représentation 2D de la hauteur par plusieurs niveaux d'altitude, animation de vol, ombre projetée au sol, profondeur visuelle, nuages/brume et parallaxe.
- Carte aérienne régionale ou secteurs aériens connectés, distincts des cartes terrestres détaillées.
- Atterrissage uniquement dans des zones autorisées et découvertes selon les règles de progression.
- Interface adaptée au tactile (joystick virtuel et commandes dédiées) et au clavier/manette sur les autres plateformes.
- Prévoir les transitions entre secteurs et le chargement de la carte terrestre d'arrivée sans donner l'impression d'une téléportation.
- **Prototype recommandé** : une petite zone de test réunissant ville, forêt, lac et relief montagneux avant extension à toute la région.
- **À préciser** : Pokémon capables de porter le joueur, conditions de déblocage dans le scénario, gestion des obstacles/altitudes, vitesse, coût éventuel et règles météo.
- La fonctionnalité est inscrite au périmètre de conception ; elle n'est pas encore implémentée.

## 2. Rencontres, capture et Pokémon sauvages

### 2.1 Capture directe hors combat
- **Décidé** — Le joueur peut tenter de capturer directement un Pokémon visible dans le monde sans déclencher un combat classique.
- Le calcul de capture repose sur le niveau de la Poké Ball, le niveau du Pokémon et sa difficulté de capture.
- Pas de modificateur lié aux PV ou aux altérations de statut pour cette capture directe.
- Les Parfums augmentent temporairement les chances de capture directe ; la durée est définie en nombre de pas.
- Les objets utilisés en combat consomment l'action du Pokémon actif ; cette règle concerne le combat classique et ne doit pas être confondue avec la capture directe.
- **À concevoir** — Feedback visuel et sonore de la tentative, réactions du Pokémon, échec/fuite et intégration tactile.

### 2.2 Apparitions massives
- **Décidé** — Déclenchement aléatoire à l'échelle d'une île/zone, et non à intervalle fixe universel.
- Une seule espèce par événement.
- Paramètres de base retenus : durée de 7 minutes, jusqu'à 12 individus simultanés, remplacement environ 15 secondes après une capture si le groupe est sous le plafond.
- L'espèce et la zone dépendront du scénario et du Pokédex régional, qui seront fournis/validés séparément.
- **À préciser** — Délais entre événements et règles de fréquence inspirées des références officielles.

## 3. Combat et défis

### 3.1 Règles générales
- **Décidé** — Présentation des combats inspirée de Pokémon Noir / Blanc, avec les mécaniques récentes compatibles avec le projet.
- Pas de Téracristallisation.
- L'IA adverse doit viser un niveau stratégique élevé, avec étude de références telles que Run & Bun et Renegade ; éviter les comportements répétitifs et trop faciles.
- Les objets de soin ne remplacent pas l'action du Pokémon actif : utiliser un objet en combat consomme cette action.

### 3.2 Prima Arenas
- **Décidé** — Les Prima Arenas remplissent le rôle des arènes, avec ordre de défi libre.
- Chaque Prima Arena dispose d'une équipe de six Pokémon.
- Formats particuliers prévus : trois combats en double et un format 3 contre 3 où le joueur inscrit six Pokémon, mais trois sont sélectionnés aléatoirement ; les autres combats suivent le format normal.
- **À préciser** — Ajustement final des niveaux des équipes adverses, notamment le détail exact de la progression des cinq premiers Pokémon et du dernier.

### 3.3 Pokémon Dominants
- **Décidé** — Niveau du Dominant : niveau du Pokémon le plus élevé du joueur + 10 + rang du Dominant.
- Un allié doit être présent dès le début du combat si cela facilite la mise en scène et l'équilibrage.
- Dominant non capturable ; Poké Balls bloquées ; objets de soin interdits.
- Immunité aux altérations majeures, dont le poison.
- À 50 % de PV, déclenchement unique d'une augmentation de statistiques ; statistiques concernées à définir.
- Pas de capture critique.

## 4. Progression, expérience et élevage stratégique

- **Décidé** — Multi Exp : objet courant, activable/désactivable dans le sac. Le Pokémon combattant reçoit 100 % de l'expérience ; 60 % de cette quantité est répartie entre les cinq Pokémon non combattants.
- **Décidé** — Les EV ne sont attribués qu'aux Pokémon ayant participé au combat, pas aux réservistes restés entièrement à l'écart.
- **Décidé** — Mew Caf : établissement personnel du protagoniste obtenu plus tard dans l'aventure.
- Recrutement d'environ cinq PNJ par paiement en Poképièces et remise d'objets demandés.
- Services envisagés/décidés pour Mew Caf : PC, maître des capacités, boutique de CT, objets d'augmentation/réduction des EV, objets stratégiques compétitifs (Orbe Vie, Ceinture Force, objets Choix, Restes, Baie Sitrus, etc.), objets Pouvoir et préparation à la méthode Masuda.
- **Décidé** — Mew Cap : objet distinct qui fixe les six IV à 31 ; récompense rare de scénario, non vendu normalement.
- **À préciser** — PNJ d'échange proposant des Pokémon étrangers, notamment un Métamorph étranger.

## 5. Méga-Évolution et transformations

- **Décidé** — Méga-Évolution débloquée plus tard via le Méga-Anneau.
- Méga-Gemmes cachées ou obtenues en récompenses de quêtes et de combats contre des Dominants.
- Le Pokémon doit tenir la Méga-Gemme compatible ; activation par une commande en combat.
- Prévoir les animations de Méga-Évolution et documenter les ressources autorisées/réutilisables.
- **Décidé** — Pas de Téracristallisation.
- **À étudier** — Réversion Primale et son intégration éventuelle aux règles du jeu.

## 6. Comptes, sauvegarde et multijoueur

- **Décidé** — Progression liée à un compte et synchronisée entre navigateur et application Android ; un compte doit retrouver sa progression sur les deux supports.
- **Décidé** — Échanges et combats en ligne dans la version navigateur.
- **À concevoir** — Sur APK, possibilité d'héberger une session locale via Wi-Fi ; Bluetooth reste une piste à étudier.
- **Décidé** — Présence partagée dans un monde virtuel : les joueurs peuvent se voir dans le même espace, tout en conservant des histoires et interactions individuelles qui ne modifient pas directement le scénario de l'autre.
- **À concevoir** — Sauvegarde robuste et synchronisation des données entre appareils.

## 7. Règles transversales de conception

- Préserver la priorité actuelle : documentation, puis architecture, puis développement du moteur.
- Les fonctionnalités inscrites ici ne doivent pas déclencher prématurément le développement du moteur.
- Toute nouvelle idée doit être ajoutée avec un statut explicite ; une idée « à préciser » ne devient pas automatiquement une règle définitive.
- Les systèmes doivent être conçus pour navigateur en premier, puis adaptés à Android ; Windows reste une cible secondaire possible.
- Concevoir les commandes et interfaces pour un usage tactile dès le départ.
- Les ressources graphiques/audio restent soumises à leur propre vérification de provenance, crédits, permission et compatibilité ; une fonctionnalité documentée n'autorise pas à importer une ressource.

## 8. Liens avec les dossiers spécialisés

Les sous-dossiers de cette catégorie restent les emplacements de documentation détaillée par thème :
- `capture/` — capture directe et règles de capture ;
- `exploration/` — déplacements, vol libre, surf et exploration ;
- `comportements_pokemon/` — comportements des Pokémon visibles ;
- `epidemies/` — apparitions massives ;
- `combat/` — règles, formats, météo, statuts et IA ;
- `experience/`, `ev_iv/`, `progression/` — progression et optimisation ;
- `mega_evolution/` — Méga-Évolution ;
- `comptes/`, `sauvegarde/`, `echanges/`, `multijoueur/` — services en ligne et locaux.

Ce registre est le point d'entrée global. Les documents spécialisés pourront détailler chaque système sans recopier inutilement toutes les règles.

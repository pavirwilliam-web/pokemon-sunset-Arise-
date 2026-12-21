# Audit des animations de combat et des bruitages — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Périmètre :** attaques, capacités, Poké Balls, changements de Pokémon, statistiques, objets et interface du sac.  
**État :** audit initial du dépôt ; inventaire des besoins défini, récupération des nouveaux packs non encore effectuée.

## 1. Conclusion de l'audit

Le dépôt contient déjà :
- les données Gen9 des attaques, capacités, objets et leurs effets dans `data/battle/gen9_battle_database.json` ;
- les comportements de combat documentés dans `docs/battle/` et les sources de simulation Pokémon Showdown épinglées ;
- six bruitages génériques de combat sous `assets/audio/sfx/` ;
- trois effets originaux : découverte shiny, super efficace et coup critique ;
- les cris Pokémon Gen1–9 sous `assets/audio/pokemon-cries/pokeapi/`.

**Ce que cela ne fournit pas :** les animations visuelles officielles ou équivalentes de chaque attaque, une bibliothèque complète de sons propres à chaque attaque, ni les séquences complètes d'interface et de Poké Ball demandées ici. L'audit de l'arborescence n'a pas identifié de collection dédiée d'animations d'attaques ni de sons d'attaques individuels. Les sprites animés de Pokémon déjà présents ne sont pas des animations d'attaques.

## 2. Règle de catalogage : une animation par attaque, pas par espèce

Les animations d'attaque doivent être inventoriées par **identifiant d'attaque**, et non dupliquées pour chaque Pokémon qui peut l'apprendre. Une même attaque peut être utilisée par de nombreuses espèces. Il faudra noter les exceptions : animations qui dépendent du lanceur, de la cible, de la forme, du terrain, de la météo ou du type de cible.

Pour chaque attaque, le futur registre doit contenir au minimum :
- identifiant stable et nom français/anglais ;
- génération ou jeu de référence ;
- disponibilité de l'animation visuelle et du bruitage ;
- fichier source, format, durée, dimensions/framerate si pertinent ;
- séquence et événements de synchronisation (départ, projectile, impact, dégâts, fin) ;
- variantes face/dos, cible simple/multiple, lanceur/cible allié ou adverse si applicables ;
- source, auteur, commit/version, licence ou autorisation déclarée, crédits et checksum ;
- état : à rechercher, trouvé, droits à vérifier, importé, contrôlé, intégré.

## 3. Familles à acquérir et documenter

### A. Animations visuelles et bruitages des attaques
- Couvrir toutes les attaques retenues dans la base Gen9 de Sunset Arise.
- Rechercher séparément la séquence visuelle et le son associé ; un fichier audio générique d'impact ne remplace pas le son propre à une attaque.
- Identifier les attaques qui partagent une animation ou un effet sonore.
- Documenter les variantes et les cas sans animation dédiée.
- Ne pas supposer que les données de combat de Pokémon Showdown contiennent les animations officielles : Showdown fournit surtout les règles et événements de simulation, pas une banque complète des assets officiels.

### B. Activation des talents/capacités
- Animation ou signal visuel d'activation ;
- bruitage d'activation ;
- affichage du nom de la capacité et ordre d'affichage lorsque plusieurs capacités se déclenchent ;
- effets persistants ou déclenchements conditionnels à distinguer des activations ponctuelles.

### C. Poké Balls et cycle de Pokémon
- lancer de la Ball ;
- ouverture et effet lumineux ;
- sortie du Pokémon et apparition sur le terrain ;
- rappel du Pokémon dans la Ball ;
- tentative de capture : absorption, fermeture, secousses, échec ou capture réussie ;
- libération après échec et retour à l'état sauvage ;
- envoi d'un Pokémon lors d'un changement volontaire ou après K.-O.
Documenter les animations et les sons correspondants séparément.

### D. Changements de statistiques et états
- hausse et baisse de chaque niveau de statistique ;
- animations spécifiques ou communes aux changements multiples ;
- activation de protections, immunités, altérations de précision/esquive ;
- statuts majeurs et états volatils ;
- son associé, lorsqu'il existe dans la référence retenue.

### E. Utilisation d'objets en combat
- animation du dresseur ou de l'objet ;
- application sur le Pokémon ;
- effets distincts pour soin, soin de statut, rappel/réanimation, boost de statistiques et objets tenus ;
- bruitages et synchronisation avec la consommation de l'objet.

### F. Sac et interface de combat — priorité au style 9G
- navigation entre les objets et déplacement du curseur ;
- changement de catégorie/poche ;
- sélection, validation, annulation et retour ;
- ouverture/fermeture du sac ;
- choix d'une Ball et confirmation de lancer ;
- transitions entre menu de combat, équipe et sac.
La référence visuelle/sonore souhaitée est la neuvième génération (Écarlate/Violet) lorsque les éléments peuvent être légalement et techniquement réutilisés. Les sons de navigation ne doivent pas être remplacés par les sons génériques de menu d'un autre jeu sans validation.

### G. Autres sons/animations de combat à ne pas oublier
- entrée sur le terrain et sortie/rappel ;
- K.-O. et disparition du Pokémon ;
- changement de météo et de terrain ;
- protections, murs, pièges et effets de terrain ;
- Méga-Évolution et retour à la forme normale ;
- coups critiques, super efficace, peu efficace, immunité et attaque manquée ;
- soin passif, dégâts résiduels, recul, drain et activation d'objet tenu ;
- victoire, défaite, fin de combat et récompenses.

## 4. Ressources déjà présentes — ne pas les compter comme couverture complète

| Ressource | Emplacement | Portée réelle |
|---|---|---|
| Bruitage attaque générique | `assets/audio/sfx/sfx-attack.ogg` | Effet générique, pas un son par attaque |
| Blocage | `assets/audio/sfx/sfx-block.ogg` | Effet générique |
| Dégâts | `assets/audio/sfx/sfx-damage.ogg` | Effet générique |
| Commande | `assets/audio/sfx/sfx-command.ogg` | Confirmation générique |
| Fin de tour | `assets/audio/sfx/sfx-turn-end.ogg` | Transition générique |
| Charge | `assets/audio/sfx/sfx-charge.ogg` | Effet générique de charge |
| Effets originaux | `assets/audio/sfx/{shiny-discovery,super-effective,critical-hit}.wav` | Trois cues originaux |
| Cris Pokémon | `assets/audio/pokemon-cries/pokeapi/` | Cris des espèces/formes, pas sons d'attaques |

La provenance des six effets génériques et des trois cues originaux est documentée dans `docs/third-party/community-battle-sfx/PROVENANCE.md`.

## 5. Stratégie de recherche et d'import

1. Construire la liste de référence des attaques/capacités/objets/événements depuis la base Gen9 existante, sans recréer les données.
2. Étudier les sources compatibles navigateur/Android et les ressources de combats DS/3DS/Switch disponibles, en séparant outils d'extraction et assets réutilisables.
3. Examiner les packs communautaires indépendamment créés et leurs licences ; privilégier les animations et sons explicitement redistribuables.
4. Pour les ressources dérivées des jeux Pokémon, consigner l'autorisation du propriétaire du projet comme déclarée, mais conserver séparément la source, le périmètre précis et les conditions de redistribution. Ne pas déduire qu'une licence d'outil couvre les fichiers extraits.
5. Importer par lots thématiques via GitHub Actions, avec fichiers de provenance, crédits, manifeste, checksums et contrôle des doublons.
6. Convertir uniquement après inventaire des formats et tests de qualité. Conserver les originaux autorisés et documenter chaque conversion.
7. Préparer ensuite un mapping runtime entre événements du moteur de combat, animation, audio et synchronisation. L'import des fichiers ne signifie pas que le moteur les joue déjà.

## 6. Priorités d'exécution

1. **Attaques Gen9 :** établir le nombre exact d'attaques retenues et une matrice animation/son par ID.
2. **Poké Ball et changement de Pokémon :** rechercher le cycle visuel et sonore complet, car il intervient dans les captures et les combats.
3. **Talents et variations de statistiques :** inventorier les effets communs et les exceptions.
4. **Objets de combat :** soin, statut, boosts, Balls et objets tenus.
5. **Sac 9G :** sons de navigation, sélection et transitions d'interface.
6. **Événements complémentaires :** K.-O., météo, terrains, protections, Méga-Évolution et résultats.

## 7. Limites et statut

- Les données et règles de combat sont déjà présentes ; elles ne constituent pas les animations.
- Les six effets génériques ne couvrent pas le catalogue des attaques.
- Aucun inventaire exhaustif animation/son par attaque n'a encore été produit.
- Aucun nouveau pack d'animations d'attaques, d'effets de capacités, de Poké Balls ou de sons du sac 9G n'est marqué comme importé par cet audit.
- Les animations/sons doivent être testés dans un runtime navigateur et Android : poids, décodage, transparence, cadence, latence et synchronisation.
- Le périmètre de ce document est un audit et un plan de récupération ; aucune intégration au moteur n'est revendiquée.

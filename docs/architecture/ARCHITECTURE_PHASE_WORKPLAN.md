# Plan de travail — Phase architecture technique

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : phase de préparation d'architecture autorisée ; aucun développement autorisé.

## 1. Objectif

Concevoir une architecture technique cohérente avec les mécaniques et contraintes déjà documentées, avant de choisir définitivement un moteur ou de commencer le développement.

Contraintes de base :
- navigateur mobile et desktop comme première cible ;
- iPhone comme environnement principal de pilotage de la création ;
- distribution Android sous forme d'APK propre dans une étape ultérieure ;
- aventure Pokémon 2D riche : exploration, cartes, PNJ, événements, combats, capture, quêtes, progression, économie et sauvegardes ;
- respect des spécifications B1 à B8 et de la spécification exploration/hors combat ;
- ne pas présumer que les ressources graphiques existantes sont toutes compatibles ;
- le scénario et le Pokédex régional sont en attente de réception : leurs données détaillées restent des points d'extension, pas des données à inventer.

## 2. Travaux de ChatGPT

### A. Transformer les spécifications en exigences techniques

Créer une matrice avec :
- identifiant d'exigence ;
- règle ou besoin source ;
- comportement attendu ;
- priorité ;
- dépendance moteur ;
- méthode de validation ultérieure ;
- statut : documenté, à préciser, dépend du scénario, dépend du moteur ou à tester.

Les règles décidées dans B1–B8 et la spécification d'exploration ne doivent pas être réinterprétées silencieusement.

### B. Définir l'architecture logique indépendante du moteur

Décrire au minimum les domaines suivants :
1. application, navigation et interface ;
2. monde, cartes, collisions, transitions et exploration ;
3. temps de jeu, cycle jour/nuit, météo et comportements des Pokémon visibles ;
4. entités, PNJ, dialogues, interactions et événements ;
5. données Pokémon : espèces, formes, stats, talents, capacités, objets et évolutions ;
6. équipes, combats, règles, IA, capture et transformations ;
7. quêtes, progression du protagoniste, récompenses et économie ;
8. inventaire, boutiques, fabrication et stockage ;
9. sauvegarde, chargement, reprise et migration ;
10. audio, animations, effets et gestion des ressources ;
11. distribution Web et emballage Android.

Pour chaque domaine, préciser responsabilités, données détenues, entrées/sorties, événements émis/reçus, dépendances et erreurs à gérer.

### C. Concevoir les données et la persistance

Préparer des modèles conceptuels pour :
- partie/profil et état de campagne ;
- Pokémon individuels, équipes et stockage ;
- inventaire, argent, objets et ressources ;
- état du monde, temps, météo et événements ;
- cartes, connexions, déclencheurs et entités ;
- quêtes, objectifs, conditions et récompenses ;
- dresseurs, équipes, rangs et compteurs de revanche ;
- paramètres, sauvegardes, versions de schéma et récupération.

Les identifiants, lieux, rencontres, dialogues, récompenses et espèces spécifiques qui dépendent du scénario/Pokédex restent à renseigner après réception des fichiers.

### D. Exigences non fonctionnelles

Établir des exigences et risques relatifs à :
- fluidité et mémoire sur iPhone et appareils Android modestes ;
- commandes tactiles, orientations et tailles d'écran ;
- chargement progressif des cartes et ressources ;
- sauvegardes robustes, atomiques si possible, avec récupération après interruption ;
- limites du stockage navigateur et stratégie d'export/import ;
- fonctionnement hors ligne ou dégradé, selon capacités du moteur ;
- sécurité et validation des données ;
- accessibilité, lisibilité et confort de jeu.

### E. Compatibilité des ressources

Relier les ressources recensées aux besoins d'architecture : sprites d'exploration, sprites Pokémon, UI, icônes, animations, cartes, audio et données. Distinguer ressource présente, format connu, licence/provenance, adaptation probable et compatibilité non démontrée. Aucun asset ne doit être modifié ou importé durant cette phase.

### F. Validation du moteur et du workflow

Préparer une batterie de preuves de concept à exécuter uniquement après présélection des candidats et autorisation spécifique :
- ouvrir et éditer un projet depuis le workflow iPhone/cloud prévu ;
- créer une carte et gérer collisions/transitions ;
- gérer un PNJ, dialogue, variables, événements et quête ;
- charger des spritesheets et animations ;
- exécuter un combat représentatif de la complexité B1–B8 ;
- sauvegarder, fermer, relancer et récupérer l'état ;
- tester navigateur mobile et desktop ;
- générer et installer un APK Android ;
- mesurer performance, mémoire, taille et limites de publication.

Ne pas lancer ces tests ni créer un prototype sans autorisation.

## 3. Coordination avec IA2

IA2 examine indépendamment les moteurs et outils, leurs documentations, leur maturité, leurs licences, les coûts et le workflow iPhone/Web/Android. Son rapport attendu est `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md`.

ChatGPT ne délègue pas à IA2 la conception de l'architecture logique. Les deux travaux seront rapprochés après remise du rapport.

## 4. Livrables attendus

1. Matrice des exigences techniques.
2. Architecture logique indépendante du moteur.
3. Modèles conceptuels de données et stratégie de persistance.
4. Exigences non fonctionnelles et analyse des risques.
5. Matrice de compatibilité ressources/besoins.
6. Plan de preuves de concept et critères éliminatoires.
7. Architecture cible argumentée après comparaison avec l'audit IA2.

Les documents détaillés seront créés progressivement, après vérification des fichiers existants pour éviter les doublons.

## 5. Hors périmètre

- aucun code ou prototype ;
- aucun moteur définitivement choisi ;
- aucune modification ou importation d'assets ;
- aucun contenu de scénario/Pokédex inventé ;
- aucune modification de Toryguite ;
- aucun développement avant validation de l'architecture et GO explicite du propriétaire.

## 6. Porte de validation

La phase architecture est terminée seulement lorsque les exigences, les modules, les données, les sauvegardes, le workflow de création, la distribution, les risques et le moteur cible sont suffisamment définis et présentés au propriétaire. Le développement commence uniquement après sa validation explicite.

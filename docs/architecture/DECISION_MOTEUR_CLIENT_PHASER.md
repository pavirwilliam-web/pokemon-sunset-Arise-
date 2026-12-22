# Décision technique — moteur client Phaser

Date : 22 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : **orientation technique retenue par le propriétaire ; validation pratique encore requise.**

## Décision

Le propriétaire retient **Phaser** comme framework/moteur 2D côté client, avec **TypeScript** comme langage principal envisagé.

Cette orientation remplace, pour le choix du moteur client, la référence provisoire antérieure à GDevelop consignée dans DEC-24 du registre d'architecture. La décision est motivée par la recherche d'un compromis entre liberté d'exploitation des ressources du projet, réduction des contraintes d'un moteur complet préconfiguré et limitation du temps consacré à recréer des fondations graphiques.

## Répartition des responsabilités

Phaser doit rester une couche technique remplaçable, chargée principalement du rendu 2D, des scènes, de la caméra, des entrées et des outils graphiques disponibles.

Les domaines suivants doivent rester indépendants de Phaser autant que raisonnablement possible :
- données Pokémon et formes ;
- règles métier, combats, captures et progression ;
- définitions de cartes, événements, dialogues et quêtes ;
- inventaire, objets et économie ;
- sauvegardes locales et synchronisation cloud ;
- contrats de services, identité et multijoueur ;
- pipeline d'import, de décodage et de conversion des ressources.

Les formats particuliers de la bibliothèque (notamment BIN/SmolTM/PAL) ne sont pas automatiquement lisibles par le navigateur ou Phaser. Leur prise en charge pourra nécessiter des décodeurs ou convertisseurs dédiés, documentés et validés, sans modifier les originaux.

## Plateformes et workflow

- Première cible : navigateur, avec interface et commandes adaptées au mobile.
- Environnement principal de pilotage du projet : iPhone.
- Le développement, les dépendances, les compilations et les tests qui ne peuvent pas être exécutés sur iPhone devront être réalisés dans un environnement distant/cloud lorsque possible.
- Cible ultérieure : APK Android, avec étude d'une enveloppe native telle que Capacitor si elle convient aux besoins réels.
- Windows reste secondaire.
- Aucun besoin de compiler ou d'installer localement les outils de développement sur l'iPhone.

## Validation obligatoire avant développement complet

Cette décision ne vaut pas validation pratique de Phaser ni autorisation de lancer le moteur complet.

Après achèvement des documents B2–B8 et de la préparation d'architecture, un prototype technique limité devra vérifier :
1. chargement et affichage d'un tileset déjà présent dans le dépôt ;
2. déplacement tactile d'un personnage animé ;
3. collisions et caméra ;
4. intégration d'un élément de l'interface Galar existante ;
5. faisabilité de chargement/décodage d'au moins un format particulier représentatif ;
6. fonctionnement et performances sur iPhone ;
7. maintenabilité de la séparation entre Phaser et les systèmes métier.

Le prototype est plafonné à trois semaines de travail de validation ; ce plafond est un objectif de cadrage, pas une garantie de délai. Aucun POC ou test pratique ne doit commencer avant l'autorisation spécifique du propriétaire au moment prévu.

## Estimation indicative de planification

Les estimations communiquées le 22 décembre 2026 sont des ordres de grandeur, pas des engagements :
- prototype technique : 1 à 3 semaines ;
- première portion jouable : 2 à 4 mois ;
- version étendue : 8 à 18 mois ;
- jeu très complet correspondant à l'ambition actuelle : 18 à 36 mois ou davantage.

Elles dépendent du périmètre final, du rythme de travail, du contenu des cartes/scénario, de la couverture des espèces/formes, des fonctionnalités réseau et des validations.

## Relation avec les décisions précédentes

- Cette décision supersède la sélection du moteur client GDevelop comme référence provisoire dans DEC-24.
- Elle ne sélectionne pas de backend : Nakama, Supabase, Firebase ou d'autres solutions restent à comparer/valider séparément.
- Elle ne sélectionne pas de moteur de combat : l'éventuelle adaptation de Pokémon Showdown reste une étude distincte.
- Les contrats de services, exigences de plateforme, contraintes de sauvegarde, sécurité et multijoueur déjà documentés restent applicables et devront être réconciliés avec cette orientation.
- Les anciens audits GDevelop restent des éléments de comparaison et de traçabilité, pas une décision actuelle de moteur.
- L'ordre de travail ne change pas : terminer les documents B2–B8, achever la phase d'architecture, puis seulement préparer et autoriser le prototype. Le scénario et le Pokédex régional restent en attente des fichiers du propriétaire.

## Hors périmètre

Aucun code de jeu, dépendance Phaser, plugin, ressource convertie, service backend ou composant Pokémon tiers n'est importé par cette décision. Aucun déploiement, export APK, POC ou test pratique n'est autorisé par ce document.

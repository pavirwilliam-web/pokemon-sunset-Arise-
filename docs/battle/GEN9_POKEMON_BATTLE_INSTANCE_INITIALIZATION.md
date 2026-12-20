# Spécification fonctionnelle Gen9 — constitution et état initial d'un Pokémon en combat

## 1. Objet

Ce document formalise la constitution d'une instance de Pokémon lorsqu'elle rejoint une rencontre : espèce et forme initiales, niveau, sexe, statistiques, IV, EV, nature, attaques et PP, capacité, objet, types et type Téracristal, PV et états de combat.

Référence choisie pour Sunset Arise : Gen9 / Pokémon Écarlate et Violet. Le snapshot de Pokémon Showdown sert de référence technique. Ses tolérances destinées aux tests et aux formats compétitifs ne sont pas nécessairement les règles de validation d'une sauvegarde d'aventure.

Cette spécification complète les documents sur les dégâts, les changements, les attaques et l'initialisation générale du combat. Elle ne programme pas le moteur.

## 2. Identité et espèce

Une instance est construite à partir d'une fiche d'équipe qui identifie au minimum une espèce reconnue. Le nom d'affichage peut être distinct de l'espèce ; il ne doit pas être utilisé comme seule clé de données.

L'instance conserve notamment :
- l'espèce de base et l'espèce/formes actuellement actives ;
- le nom du Pokémon et son identifiant de côté ;
- son niveau et son sexe ;
- ses types de base et ses types apparents ;
- ses statistiques de base calculées ;
- son état de capacité, d'objet, de statut et de conditions volatiles ;
- ses attaques et leurs PP ;
- son état de combat et son emplacement.

Une espèce inconnue doit faire échouer la création de l'instance plutôt que produire un Pokémon partiellement initialisé.

## 3. Niveau, sexe, bonheur et attributs secondaires

Dans le snapshot, le niveau provient de `adjustLevel`, sinon de `level`, sinon d'une valeur par défaut de 100 ; il est borné techniquement entre 1 et 9999. Cette limite supérieure est une capacité de test du simulateur, pas une règle de progression Gen9.

Le sexe explicite est utilisé s'il est valide ; sinon le sexe fixe de l'espèce est appliqué, ou une valeur est échantillonnée si l'espèce ne fixe pas le sexe. Les espèces sans sexe sont représentées par une valeur vide dans l'état de combat.

Le bonheur/amitié est borné entre 0 et 255 et vaut 255 par défaut dans ce constructeur. Les jeux d'aventure doivent plutôt initialiser et faire évoluer cette valeur selon leurs propres règles de capture, d'élevage, de soins et d'objets.

La Poké Ball est un attribut conservé pour l'identité et l'affichage ; elle n'a pas d'effet direct général sur les calculs de combat. Les champs Dynamax/Gigamax sont historiques ou propres à d'autres générations et ne doivent pas être activés dans le profil de combat Gen9 retenu par Sunset Arise.

## 4. IV, EV et nature

Le constructeur normalise les six valeurs individuelles IV et EV :
- IV : valeur par défaut 31 pour chaque statistique ; bornage technique 0 à 31 ;
- EV : valeur par défaut 0 ; bornage technique 0 à 255 ;
- les six statistiques sont PV, Attaque, Défense, Attaque Spéciale, Défense Spéciale et Vitesse.

La limite individuelle de 255 observée dans le simulateur est un bornage de données, pas la règle complète de distribution EV de Gen9. Les règles de sauvegarde doivent appliquer séparément les limites de jeu : maximum 252 EV sur une statistique et 510 EV cumulés.

La nature est résolue depuis le catalogue des natures et intervient dans le calcul des statistiques. Une nature neutre n'applique pas de hausse/baisse. Une nature inconnue ou invalide ne doit pas être acceptée silencieusement dans une sauvegarde.

Le calcul concret des statistiques est délégué à la fonction de calcul du simulateur (`spreadModify`) à partir des statistiques de base de l'espèce et de la fiche IV/EV/nature/niveau. La formule et les modificateurs en combat sont détaillés dans `GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md` ; cette spécification ne crée pas une seconde formule concurrente.

## 5. Initialisation des PV et statistiques stockées

La fonction de définition d'espèce calcule les statistiques à partir des statistiques de base et de la fiche de répartition. Les statistiques non-PV sont stockées dans l'état de combat. La Vitesse courante de base est initialisée depuis la Vitesse calculée.

Les PV maximum, PV de base maximum et PV courants sont initialisés lorsque l'instance n'a pas encore de maximum établi. Pour une forme possédant une valeur spéciale de PV maximum, cette valeur remplace le calcul ordinaire.

Il faut distinguer :
- statistiques de base calculées à partir de l'espèce et de la fiche ;
- statistiques stockées avant les rangs temporaires ;
- rangs de statistiques (boosts) ;
- modificateurs temporaires dus aux capacités, objets, statuts, météo ou terrain ;
- PV courants et PV maximum.

Ces couches ne doivent pas être fusionnées dans un seul nombre mutable : les changements de forme, les boosts, les baisses et les changements de combat ont des règles de conservation différentes.

## 6. Attaques et PP

La fiche d'équipe fournit les attaques. Chaque attaque est résolue contre le catalogue ; les entrées inconnues sont ignorées par le constructeur du simulateur, mais Sunset Arise devrait rejeter une sauvegarde invalide ou la réparer explicitement avec journalisation.

Le snapshot crée des emplacements d'attaque contenant notamment :
- identifiant et nom ;
- PP courants et PP maximum ;
- cible ;
- état désactivé et source de désactivation ;
- indicateur d'utilisation pendant le tour.

Les PP initiaux sont calculés à partir des PP de base et des PP Ups. Le constructeur Showdown utilise normalement trois PP Ups pour les attaques qui les acceptent. Ce choix de construction d'équipe compétitive ne doit pas être repris comme règle d'obtention automatique dans l'aventure.

Le jeu doit conserver séparément les PP courants dans la sauvegarde. Les attaques apprises, oubliées, réapprises et leurs PP relèvent aussi du système de progression hors combat.

## 7. Capacité et objet tenus

La capacité de base et la capacité active sont initialisées depuis la fiche. Un état d'effet distinct est créé pour elle. L'objet tenu et son état d'effet sont initialisés de la même manière.

Cette distinction permet de gérer correctement :
- capacité supprimée, remplacée ou temporairement ignorée ;
- objet consommé, retiré, échangé ou remplacé ;
- réinitialisation de certains états lors d'un changement ;
- effets de capacité et d'objet déclenchés à l'entrée ou à la sortie.

Les effets détaillés sont décrits dans les spécifications des capacités, objets et interactions croisées. La fiche persistante du Pokémon doit rester distincte de son état temporaire en combat.

## 8. Types et Téracristallisation

Les types initiaux sont ceux de l'espèce/forme de base. Le type Téracristal est conservé séparément ; dans le snapshot, il est initialisé depuis la fiche ou, à défaut, depuis le premier type de l'espèce.

Le type Téracristal n'est pas le type actif avant activation. L'état doit distinguer :
- types de base ;
- types actifs et types ajoutés ;
- type apparent connu de l'adversaire ;
- type Téracristal propre au Pokémon ;
- état Téracristallisé et type Stellar éventuel après activation.

Les règles de transformation, STAB, immunités et changement de types sont détaillées dans les documents de dégâts, d'efficacité des types et de résolution des attaques. L'instance ne doit pas confondre type Téracristal stocké et Téracristallisation déjà activée.

## 9. États temporaires initiaux

À la création d'une nouvelle instance de combat, le Pokémon commence normalement sans statut majeur ni condition volatile, avec les boosts à zéro et sans transformation temporaire.

L'état comprend notamment :
- statut majeur et état associé ;
- conditions volatiles ;
- boosts de statistiques, précision et esquive ;
- état de transformation et d'illusion ;
- capacité et objet actifs ;
- état de K.-O. et file de K.-O. ;
- historique des attaques et dégâts ;
- état d'activité, emplacement et compteurs de tours ;
- disponibilité des mécaniques de combat, dont la Téracristallisation.

Ces champs sont des états de combat, non des attributs à tous conserver dans la sauvegarde du Pokémon. Les états persistants (PV hors combat, statut hors combat si le jeu le souhaite, PP, amitié, expérience, etc.) doivent avoir un modèle de sauvegarde distinct et explicite.

## 10. Changements de forme et transformation

Le changement de forme passe par une fonction dédiée qui recalcule les statistiques et les types depuis les données de la nouvelle forme, puis applique les règles propres à la source de changement. Les changements de forme peuvent aussi modifier capacité, apparence, type et disponibilité de certaines mécaniques.

La transformation en un autre Pokémon est un cas distinct d'un changement permanent de forme : elle copie des propriétés de la cible selon des règles spécifiques, sans remplacer l'identité persistante du Pokémon transformé. Elle ne doit pas écraser la fiche de sauvegarde originale.

Les formes conditionnelles, les formes liées aux objets, les formes de combat et les cas particuliers de Téracristallisation nécessitent des règles explicites par espèce. Il ne suffit pas de remplacer un identifiant d'espèce.

## 11. Validation recommandée pour Sunset Arise

Avant d'accepter une fiche d'équipe ou une sauvegarde :
1. espèce et forme autorisées dans le jeu ;
2. niveau conforme à la progression et à la rencontre ;
3. sexe autorisé par l'espèce ;
4. IV et EV dans leurs plages, avec plafond EV individuel et total ;
5. nature existante ;
6. attaques apprises ou accordées par scénario, quatre emplacements maximum selon le choix de jeu ;
7. PP cohérents avec les PP Ups et l'attaque ;
8. capacité appartenant aux capacités autorisées de l'espèce, sauf exception scénarisée ;
9. objet existant et autorisé ;
10. type Téracristal valide dans le jeu ;
11. PV courants compris entre zéro et PV maximum ;
12. cohérence entre statut persistant et état de combat.

Le simulateur de référence accepte certains ensembles compétitifs et données de test qui ne sont pas nécessairement des Pokémon légitimement obtenables dans une aventure. Une validation de format ne prouve donc pas la légalité de capture ou d'obtention.

## 12. Sources et limites

Snapshot Showdown épinglé : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.

Fichiers inspectés :
- `sim/pokemon.ts` : constructeur, IV/EV, niveau, sexe, bonheur, attaques/PP, capacité, objet, types, type Téracristal, définition d'espèce, statistiques et formes ;
- `sim/teams.ts` : structure des fiches d'équipe et bornes documentées des IV/EV/niveau ;
- `sim/dex.ts` : catalogue des natures et utilitaires de données.

Documents connexes :
- `docs/battle/GEN9_DAMAGE_POWER_AND_STAT_MODIFIERS.md`
- `docs/battle/GEN9_BATTLE_DATABASE_AUDIT.md`
- `docs/battle/GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_HELD_ITEMS_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_SWITCHING_ENTRY_HAZARDS_AND_FAINT_REPLACEMENT.md`

Analyse statique uniquement. Aucune simulation exhaustive, aucun test de sauvegarde, aucune intégration runtime et aucune programmation du moteur n'ont été effectués.

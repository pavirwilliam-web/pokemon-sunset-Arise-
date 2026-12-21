# Revue ChatGPT — audit IA2 de faisabilité moteurs et workflow

**Projet :** Pokémon Sunset Arise  
**Rapport examiné :** `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md`  
**Livraison IA2 :** commit `6eda0657bd596cd58030f4a7e0269b4c52295bd9`  
**Date de revue :** 21 décembre 2026  
**Statut :** revue documentaire terminée ; rapport accepté comme contribution de comparaison, avec limites et arbitrages réservés au propriétaire.

## 1. Conclusion

Le rapport IA2 répond utilement à la mission documentaire : il compare les moteurs/éditeurs pertinents, distingue les capacités annoncées des capacités testées, étudie le workflow iPhone/Web/Android, relève les risques de sauvegarde, de licence, de coûts et de pérennité, puis définit des critères éliminatoires et des preuves à obtenir.

**Avis : accepté comme audit documentaire.** Il ne valide aucun moteur en pratique, ne constitue pas un POC et ne modifie pas la décision de cadrage déjà approuvée. La référence provisoire GDevelop + Nakama + candidat Pokémon Showdown demeure la base documentaire jusqu'à nouvel arbitrage explicite du propriétaire.

## 2. Constats principaux retenus

### 2.1 DreamMist

Le rapport identifie correctement son intérêt : une base monster-catching avec des fonctions Pokémon, histoire, quêtes, événements et sauvegarde déjà présentes. Il relève aussi des risques qui doivent rester des portes d'élimination :

- limite documentaire de 40 cartes additionnelles, en plus de la carte extérieure principale ; le nombre réel de lieux/cartes de Sunset Arise reste inconnu tant que le scénario n'est pas reçu ;
- combat fondé sur la Génération III, qui ne démontre pas la conformité aux règles B1–B8 ;
- Conseil 4, Champion et fin de campagne non établis comme fonctions natives complètes ;
- pipeline APK natif non établi ;
- dépendance à la sauvegarde cloud/configuration externe pour la synchronisation ;
- licence AGPL-3.0 du code, à analyser séparément des droits des assets et données Pokémon.

**Conséquence :** DreamMist mérite de rester dans la comparaison, mais ne peut pas être considéré comme une solution prête ni présélectionné définitivement. Sa priorité de test proposée par IA2 ne remplace pas la référence provisoire approuvée.

### 2.2 GDevelop

Le rapport le considère comme le candidat le plus favorable au workflow de création mobile et à la distribution Web puis Android. Il distingue correctement l'éditeur événementiel, l'application iOS et les services de build des systèmes de jeu eux-mêmes.

Réserves maintenues :
- aucun système Pokémon complet B1–B8 n'est fourni par défaut ;
- les cartes, données, combats, progression, Ligue et sauvegardes de campagne nécessitent une conception et une réalisation dédiées ;
- l'existence de l'application iOS ne prouve pas qu'un projet volumineux sera productif à maintenir sur iPhone ;
- le cloud de projet GDevelop n'est pas la sauvegarde cloud des campagnes des joueurs ;
- quotas, offres, builds et coûts devront être revérifiés au moment d'un éventuel usage.

**Conséquence :** GDevelop reste cohérent comme référence provisoire, mais son aptitude réelle à porter le projet dépend des preuves futures POC-01 à POC-10 et des critères d'architecture.

### 2.3 Construct 3 et autres références

Construct 3 est correctement classé comme candidat secondaire : l'édition mobile est surtout adaptée aux petites modifications/revues et le modèle d'abonnement/export doit être pris en compte. Godot et Phaser sont des références techniques crédibles mais ne répondent pas directement au workflow sans ordinateur. RPG Maker MZ, PSDK, OpenMon historique et Kanto Open World sont des références ou options de contexte, pas des solutions validées pour la cible iPhone/Web.

La distinction entre le dépôt historique OpenMon et le produit commercial OpenMon.io est importante et doit être conservée ; leurs technologies, licences et maturités ne doivent pas être fusionnées.

## 3. Réconciliation avec le cadrage existant

Le projet dispose déjà d'une référence provisoire approuvée :

- GDevelop pour le client et la présentation ;
- Nakama comme backend de référence provisoire ;
- Pokémon Showdown comme candidat de simulateur, isolé derrière un adaptateur de combat.

La recommandation IA2 de placer DreamMist en premier dans une future séquence de comparaison ne contredit pas nécessairement ce cadrage : elle propose une hypothèse de comparaison à éprouver, pas une décision de remplacement. Pour éviter toute ambiguïté, la référence approuvée reste GDevelop + Nakama + candidat Showdown jusqu'à décision du propriétaire. DreamMist peut être réévalué comme solution alternative si un critère éliminatoire GDevelop échoue ou si le propriétaire demande une comparaison pratique.

L'audit IA2 est centré sur les moteurs/éditeurs et le workflow. Il ne remplace pas :

1. la matrice de validation Nakama (identité, trois profils, stockage versionné, synchronisation, conflits, idempotence et échanges atomiques) ;
2. la matrice de conformité du candidat Showdown aux règles B1–B8, y compris les extensions Sunset Arise ;
3. la validation des frontières entre Nakama et le simulateur, l'autorité de combat et la persistance des résultats ;
4. les tests réels sur iPhone, navigateur mobile et Android, qui restent soumis à autorisation.

## 4. Réserves et limites de la revue

- Cette revue vérifie la cohérence du rapport IA2 avec les décisions et documents internes consultés ; elle ne reproduit pas tous les essais ou toutes les recherches de sources externes cités par IA2.
- Les capacités qualifiées « documentées » restent documentaires. Aucun test réel sur iPhone, Safari, Android ou un moteur n'est attesté.
- Les plafonds, prix, quotas, offres, politiques de sauvegarde et états de disponibilité peuvent évoluer et devront être revalidés avant décision ou achat.
- La liste des lieux/cartes et le Pokédex régional ne sont pas disponibles ; aucune conclusion sur la capacité de DreamMist à héberger toute la région n'est possible.
- Les droits d'assets Pokémon, les autorisations directes rapportées par le propriétaire et les licences de code restent des sujets distincts. Cette revue ne constitue pas un avis juridique.
- Aucun moteur, backend, simulateur, hébergeur ou abonnement n'est définitivement validé par cette revue.

## 5. Prochaines étapes documentaires

1. Conserver GDevelop + Nakama + candidat Showdown comme référence provisoire, sans prétendre à une compatibilité pratique démontrée.
2. Compléter la matrice de validation Nakama à partir des exigences NET et des contrats existants.
3. Compléter la matrice de conformité Showdown contre B1–B8, en séparant les règles natives, les extensions nécessaires et les règles non couvertes.
4. Préparer les portes et critères de POC, mais ne les exécuter qu'après GO spécifique du propriétaire.
5. Reprendre la comparaison des cartes, de la Ligue et des données lorsque le scénario et le Pokédex régional seront fournis.
6. Réévaluer les coûts et conditions commerciales seulement au moment où un candidat sera réellement envisagé pour un test.

## 6. Décision de revue

- Audit IA2 moteurs/workflow : **livré et accepté comme contribution documentaire**.
- Choix final du moteur : **non effectué** ; référence provisoire existante conservée.
- Compatibilité iPhone/Web/Android : **non testée**.
- DreamMist : **candidat alternatif à risque**, pas moteur sélectionné.
- GDevelop : **référence provisoire**, pas moteur techniquement validé.
- Nakama et Showdown : **travaux de validation documentaire dédiés encore nécessaires**.
- POC, code, intégration, compilation, déploiement et test pratique : **non autorisés** par cette revue.

**Fin de revue.**

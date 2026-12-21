# Arbitrages propriétaire — persistance, synchronisation et restauration

**Date :** 21 décembre 2026  
**Périmètre :** P2.05, P2.08 et P2.17  
**Statut :** brief de décision documentaire ; aucune option n'est approuvée par sa publication.  
**Références :** `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md`, `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`, `TECHNICAL_REQUIREMENTS_MATRIX.md`.

## 1. Objet et règles de lecture

Ce brief rassemble les décisions produit qui conditionnent les contrats de sauvegarde et de synchronisation. Les invariants de sécurité déjà documentés restent applicables quelle que soit l'option retenue : ne jamais écraser silencieusement une tête plus récente, préserver la dernière révision valide, refuser toute promotion après fencing, ne pas réactiver un profil supprimé et ne pas fusionner implicitement deux lignées.

Les options ci-dessous sont des possibilités à instruire, pas des recommandations dissimulées. Aucun délai, quota, seuil, format, fournisseur ou mécanisme physique n'est fixé ici.

## 2. Décisions à prendre

### DEC-43 — Expérience joueur lors d'un conflit de synchronisation

**Question :** que doit pouvoir faire le joueur lorsque deux appareils ont produit des branches concurrentes ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Choix guidé entre révisions | Présenter les deux états, leurs dates/appareils et un résumé des différences ; le joueur choisit une branche à restaurer comme nouvelle révision. | Contrôle explicite ; réduit les pertes silencieuses. | Interface et résumé de différences complexes ; le joueur peut mal comprendre les conséquences. |
| B. Conserver la branche principale et mettre l'autre en attente | Aucune fusion ; la branche secondaire reste récupérable via un parcours avancé. | Parcours courant plus simple ; évite une décision forcée. | Risque que le joueur ne retrouve pas la branche secondaire ; politique de conservation nécessaire. |
| C. Résolution assistée par règles par domaine | Le système propose une résolution pour des catégories explicitement sûres et bloque les catégories ambiguës. | Peut réduire les choix manuels. | Règles métier difficiles ; risque de duplication/perte d'objets, récompenses ou progression narrative. |

**Décision attendue :** option de base, présentation des différences, possibilité de revenir sur le choix et catégories qui ne peuvent jamais être fusionnées automatiquement.  
**Invariants non négociables :** aucune fusion de Pokémon, inventaire, monnaie, progression ou récompenses sans règle explicite et preuve d'intégrité.

### DEC-44 — Politique de fonctionnement hors ligne et reprise multi-appareils

**Question :** jusqu'où une progression hors ligne peut-elle être considérée comme valide avant réconciliation cloud ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Offline permissif, promotion différée | Autoriser la progression locale ; au retour réseau, soumettre une candidate et résoudre les conflits avant promotion. | Expérience hors ligne fluide. | Conflits plus fréquents ; nécessite une séparation nette entre état local et état cloud confirmé. |
| B. Offline limité aux activités sans concurrence | Autoriser uniquement les activités déclarées sûres ; bloquer certaines opérations persistantes ou sociales. | Réduit les conflits et les abus. | Expérience plus restrictive ; liste d'activités à maintenir. |
| C. Session hors ligne avec réservation préalable | Le service accorde avant déconnexion un périmètre de progression temporairement exclusif ou limité. | Peut réduire certaines collisions. | Mécanisme complexe, disponibilité limitée, expiration et révocation à définir. |

**Décision attendue :** activités permises hors ligne, opérations interdites, comportement si le profil est modifié sur un autre appareil, et règle de reprise après longue déconnexion.  
**Invariant non négociable :** une copie locale ou candidate hors ligne n'acquiert jamais à elle seule le droit de promotion cloud.

### DEC-45 — Politique de conservation des révisions de campagne

**Question :** quelles révisions conserver et selon quelles règles ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Fenêtre glissante | Conserver les révisions les plus récentes selon une limite à décider, avec exceptions pour les révisions référencées. | Prévisibilité du stockage. | Peut supprimer trop tôt un historique utile ; limite à définir après mesure. |
| B. Jalons + fenêtre glissante | Protéger certains jalons (avant/après événements majeurs) et compléter par une fenêtre récente. | Meilleure récupération de progression importante. | Définition des jalons et coûts supplémentaires. |
| C. Politique adaptative par activité | Adapter la conservation selon activité, fréquence de mutation et taille. | Peut optimiser les coûts. | Comportement plus difficile à expliquer et à auditer. |

**Décision attendue :** nombre/fenêtre, jalons protégés, traitement des branches concurrentes, exports et copies locales, exceptions de rétention et règles de purge.  
**Dépendance :** DEC-39 et DEL-04/07/12 ; aucune durée ne peut être inférée de ce brief.

### DEC-46 — Durée de conservation des clés d'idempotence et statuts d'opération

**Question :** combien de temps une opération déjà acceptée doit-elle rester consultable et protégée contre le rejeu ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Fenêtre bornée | Conserver les clés et résultats pendant une durée définie ; après expiration, appliquer une règle explicite aux anciennes demandes. | Coût de stockage borné. | Rejeu tardif plus difficile à distinguer ; fenêtre à mesurer. |
| B. Conservation par catégorie de risque | Durées distinctes pour sync, import, restauration, suppression et migration. | Ajustement aux conséquences métier. | Politique et exploitation plus complexes. |
| C. Tombstone minimal durable | Conserver durablement une preuve minimale de consommation de clé, sans garder toute la charge utile. | Anti-rejeu renforcé avec minimisation possible. | Gestion du volume, confidentialité et purge à définir ; la preuve minimale doit suffire à prévenir la réutilisation. |

**Décision attendue :** durée/catégorie, données minimales conservées, résultat retourné après expiration et compatibilité avec la suppression du compte/profil.  
**Invariant non négociable :** même identifiant avec une charge différente ne doit jamais être interprété comme la même opération.

### DEC-47 — Autorité de réconciliation après restauration d'une sauvegarde d'infrastructure

**Question :** quelle source durable fait autorité lorsqu'une restauration d'infrastructure remet en ligne un snapshot antérieur à des suppressions ou révocations ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Registre séparé des suppressions/révocations | Réconcilier le snapshot avec un registre durable indépendant avant réouverture des écritures. | Séparation claire de l'état métier et des barrières anti-résurrection. | Dépendance à la disponibilité et à la réplication du registre. |
| B. Journal durable append-only réconcilié | Rejouer les événements de suppression/révocation postérieurs au snapshot avant ouverture. | Historique explicable et audit possible. | Ordre, rétention, rejeu idempotent et intégrité du journal à garantir. |
| C. Restauration isolée jusqu'à vérification manuelle | Garder le service en lecture seule/isolé tant que la preuve de cohérence n'est pas établie. | Comportement prudent en cas d'incertitude. | Indisponibilité potentiellement prolongée et intervention opérationnelle. |

**Décision attendue :** autorité de référence, comportement si cette autorité est indisponible, ordre de réconciliation et critères de réouverture.  
**Invariant non négociable :** aucune écriture ne reprend si l'état de suppression ne peut pas être vérifié.

### DEC-48 — Politique de compatibilité des migrations de sauvegarde

**Question :** comment traiter une sauvegarde issue d'une version ancienne, récente ou inconnue ?

| Option | Comportement | Avantages | Coûts / risques |
|---|---|---|---|
| A. Migration directe prise en charge | Migrer uniquement les chemins de versions explicitement supportés vers une candidate isolée. | Parcours utilisateur plus fluide. | Matrice de migration à maintenir et valider. |
| B. Versions intermédiaires obligatoires | Migrer par étapes versionnées ; refuser si une étape manque. | Transformations plus contrôlables et auditables. | Plus de travail et d'étapes pour les archives anciennes. |
| C. Refus et conservation de l'archive | Refuser les versions non supportées sans altérer le fichier source ni la sauvegarde cible. | Risque faible de corruption silencieuse. | Restauration impossible tant qu'un convertisseur n'existe pas. |

**Décision attendue :** versions supportées, durée de support, traitement des versions inconnues/récentes et politique de dépréciation.  
**Invariant non négociable :** toute migration est non destructive ; source et dernière révision cible valide restent intactes jusqu'à promotion confirmée.

### Portée à couvrir par l'arbitrage DEC-48

L'arbitrage doit distinguer explicitement :
- schéma/format de sauvegarde ;
- versions et dépendances des paquets de contenu (espèces/formes, attaques, capacités, objets, cartes, quêtes et ressources) ;
- version des règles de jeu/progression ;
- build, plateforme et capacités de lecture/écriture du client ;
- compatibilité ascendante/descendante, anciens appareils reconnectés après migration et conditions d'une éventuelle lecture seule sûre ;
- champs/références inconnus, capacité de préservation opaque, migration directe ou par étapes, échec partiel, migrations concurrentes, correction/downgrade et rétention de la source.

Les contrats associés sont décrits dans CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md §19, PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md §20 et CLIENT_SERVICE_CONTRACTS.md §33. Ces règles cadrent la décision sans choisir l'option A, B ou C.

## 3. Ordre de décision proposé

1. DEC-44 (hors ligne) et DEC-43 (conflits) : définissent le comportement visible et les opérations concurrentes.
2. DEC-45 et DEC-46 : définissent conservation, reprise et protection contre le rejeu.
3. DEC-47 : définit la reprise après incident d'infrastructure.
4. DEC-48 : définit la compatibilité des archives et migrations.

Cet ordre est une proposition de préparation, pas une dépendance technique irréversible. DEC-39 doit être arbitré conjointement avec DEC-45/46/47 pour éviter des durées incohérentes entre révisions, clés, journaux et preuves anti-résurrection.

## 4. Questions qui restent hors de ce brief

- Choix de base de données, stockage objet, transport, API, verrou, bail ou transaction.
- Format physique, compression, chiffrement, gestion/récupération des clés.
- Seuils chiffrés de taille, fréquence, nombre de révisions, délais et rétention.
- Politique juridique de conservation/effacement, qui exige une revue adaptée.
- Interface finale et copie de secours téléchargeable.
- Tests, POC, benchmark, intégration et déploiement.

## 5. Statut et prochaines preuves

Les DEC-43 à DEC-48 sont des questions ouvertes soumises au propriétaire. Aucune option n'est approuvée. Les invariants déjà publiés restent applicables. Après arbitrage, mettre à jour les contrats client/services, le protocole cloud sync, le modèle de persistance, la matrice des exigences et les cas de conformité concernés.

**Aucun code, test pratique, POC, benchmark ou déploiement n'a été lancé ou autorisé par ce document.**

### Complément DEC-47 — autorité et qualité des preuves requises

L'arbitrage ne porte pas seulement sur l'option d'infrastructure de reprise (registre distinct, journal durable ou restauration isolée). Il doit également préciser :
- quelle autorité métier peut attester chaque catégorie d'effet et comment elle est identifiée ;
- comment les attestations relient opération, empreinte, effet, cible, séquence/révision et contexte de restauration ;
- comment établir intégrité, provenance, complétude et validité au point de décision ;
- comment une opération multi-domaines agrège les preuves sans donner au coordinateur un pouvoir d'attestation métier ;
- quelles preuves indépendantes sont nécessaires pour rouvrir les écritures, et qui autorise cette réouverture ;
- quel comportement conservatoire s'applique si l'autorité, la preuve ou le lien causal est indisponible ou contradictoire ;
- comment préserver les autorités spécialisées Trade, Battle Authority, profil et suppression.

Les états CONFIRMED_COMMITTED, CONFIRMED_NOT_APPLIED, PARTIAL, INDETERMINATE et CONTRADICTORY du protocole §22 sont une base de discussion, pas des états techniques approuvés. Aucune signature, clé, horloge, journal, quorum ou technologie n'est présélectionné.

# Revue indépendante IA2 — contrat d'autorisation Identité/Profils

**Projet :** Pokémon Sunset Arise  
**Branche examinée :** `main`  
**Référence de coordination :** commit `5dddcf4fb474ab19815e1dacd7b2ce321392d96f`  
**Mission :** `docs/coordination/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW_MISSION.md`  
**Nature :** revue documentaire uniquement  
**Date de revue :** 21 décembre 2026

## 1. Verdict global

**COHÉRENT AVEC RÉSERVES IMPORTANTES.**

Le contrat d'identité et d'autorisation est globalement cohérent avec les contrats clients/services, le modèle de persistance, la matrice des responsabilités, le modèle compte/profil/sauvegarde et la traçabilité des exigences. Les invariants essentiels sont répétés de façon compatible : identité issue d'une session vérifiée, propriété du profil contrôlée côté autorité, quota atomique de trois profils, révocation distincte de la suppression, idempotence des mutations, promotion contrôlée des sauvegardes et isolation stricte entre présence sociale et campagne privée.

La revue ne relève **pas de contradiction fondamentale** qui invaliderait le modèle conceptuel. En revanche, plusieurs menaces identifiées dans le modèle de sécurité ne sont pas traduites en contrôles contractuels assez précis, et certains points essentiels restent ouverts au point de ne pas permettre une validation de sécurité ou une implémentation sûre sans arbitrage complémentaire.

**Aucun élément n'a été testé techniquement.** Le verdict porte uniquement sur la cohérence et la couverture documentaire ; il ne constitue ni une approbation technique finale ni une autorisation de développement.

## 2. Résumé exécutif

### Points solides

- Les identifiants transmis par le client servent à désigner une ressource, jamais à prouver un droit.
- La distinction compte / profil / installation / session est explicite dans le contrat principal et cohérente avec le modèle de données.
- La vérification d'appartenance compte-profil est exigée pour chaque lecture et écriture.
- Le quota de trois profils est contrôlé atomiquement, y compris en cas de créations concurrentes.
- La révocation d'une installation ou session ne doit pas supprimer le compte ni les profils.
- Les mutations durables sont protégées conceptuellement par identifiant d'opération, préconditions et contrôle au point d'effet.
- Les sauvegardes candidates, les révisions parentes et la promotion atomique sont cohérentes entre contrat et persistance.
- La présence parallèle est correctement isolée des données de campagne.

### Réserves prioritaires

1. La liaison d'une identité externe ou d'un nouvel appareil n'impose pas encore explicitement une preuve récente et renforcée du titulaire, une notification de sécurité et une voie de révocation.
2. La limitation de débit et les règles anti-énumération des parcours de connexion/récupération sont évoquées dans le modèle de menaces, mais ne sont pas reprises comme exigences explicites dans le contrat principal.
3. Le sort des opérations déjà engagées au moment d'une révocation est formulé comme deux options alternatives, sans règle choisie ni point de linéarisation.
4. Les rôles internes et l'accès de support restent trop génériques : justification, durée limitée, approbation, séparation des tâches et audit des accès ne sont pas contractualisés.
5. La compatibilité des versions clientes est mentionnée, mais aucune politique minimale de version/refus de clients obsolètes n'est spécifiée.
6. Le cycle de vie des profils supprimés, archivés ou en récupération et son effet exact sur le quota restent à arbitrer.
7. Les menaces liées à la chaîne de livraison et à la protection des journaux ne sont pas suffisamment rattachées à des contrôles vérifiables dans le contrat d'identité.

## 3. Constats détaillés

### IDP-REV-01 — Majeur — Liaison d'identité et ajout d'appareil insuffisamment encadrés

**Sources :** contrat principal §§4.1 et 4.5 ; modèle de menaces TH-IDP-05 ; contrat client/service §26.2.

**Preuve :** le contrat principal indique qu'une installation est associée après authentification réussie et que la liaison doit être autorisée, mais il ne prescrit pas explicitement une ré-authentification récente/renforcée, une confirmation indépendante, une notification au titulaire existant ni une procédure claire de révocation de l'identité nouvellement liée. Or TH-IDP-05 exige une preuve récente et explicite du titulaire, une notification et la possibilité de révocation.

**Conséquence :** un parcours de liaison insuffisamment défini pourrait permettre à une session déjà compromise ou persistante d'ajouter un moyen d'accès contrôlé par un tiers. Le risque concerne aussi l'association d'un nouvel appareil.

**Correction proposée :** ajouter au contrat une exigence métier explicite de preuve récente du contrôle du compte pour toute liaison/déliaison sensible, une confirmation adaptée au canal disponible, une notification de sécurité et une procédure d'annulation/révocation. Les modalités techniques et le fournisseur restent à choisir.

### IDP-REV-02 — Majeur — Anti-énumération et limitation de débit incomplets dans le contrat principal

**Sources :** contrat principal §§4.1 et 6 ; modèle de menaces TH-IDP-04 ; contrat client/service §26.4.

**Preuve :** le contrat principal indique de ne pas révéler si une adresse ou un identifiant est enregistré et envisage une réponse publique identique pour une ressource inexistante ou non accessible. TH-IDP-04 demande en plus des réponses uniformes, une limitation de débit et une procédure de récupération résistante à l'énumération. La limitation de débit n'est pas explicitement contractualisée dans le document principal ni dans la section 26.4.

**Conséquence :** l'uniformité des messages seule ne protège pas contre l'énumération par volume, fréquence, différences de délais, parcours de récupération ou effets secondaires observables.

**Correction proposée :** ajouter une exigence transversale de limitation de débit et d'abus pour connexion, récupération, liaison et vérification d'identité ; demander une cohérence des réponses observables (contenu, codes publics et effets de bord) sans imposer de fournisseur ni de seuil chiffré avant arbitrage.

### IDP-REV-03 — Majeur — Course entre révocation et opération déjà engagée non tranchée

**Sources :** contrat principal §§2.5 et 4.5–4.6 ; contrat client/service §26.3 ; persistance §6.

**Preuve :** le contrat principal exige qu'une session révoquée ne puisse plus réaliser de nouvelle opération protégée et renvoie la propagation à une politique à définir. Le contrat client/service §26.3 dit qu'une opération déjà engagée doit soit être annulée avant effet, soit ne terminer que si une validation finale confirme encore l'autorisation. Les deux comportements sont proposés comme alternatives, sans règle générale, frontière de commit ni définition du point où l'opération devient irréversible.

**Conséquence :** deux services pourraient appliquer des politiques différentes : une révocation pourrait être déclarée effective alors qu'une mutation durable commencée auparavant est encore validée ailleurs. Le risque est particulièrement sensible pour suppression/restauration de profil, promotion de sauvegarde et liaison d'identité.

**Correction proposée :** définir une règle d'ordre cohérente : moment de prise d'effet de la révocation, moment de vérification finale, comportement des opérations en vol et résultat observable côté client. Documenter une frontière transactionnelle/point de linéarisation par famille d'opérations. La solution de verrouillage, transaction ou propagation reste une décision technique.

### IDP-REV-04 — Majeur — Accès opérateur et support trop peu spécifiés

**Sources :** contrat principal §3 ; modèle de menaces TH-OPS-01 ; contrat client/service §26.4 ; matrice des domaines §8.

**Preuve :** la matrice du contrat principal prévoit un opérateur interne avec accès limité, contrôlé, journalisé et révisable. Le modèle de menaces TH-OPS-01 demande également moindre privilège, séparation des environnements, accès temporaire et journal d'audit. Le contrat ne précise pas les conditions de justification, la durée, le périmètre par dossier, l'approbation, la séparation des tâches ou le traitement d'urgence (« break glass »).

**Conséquence :** l'expression « opérateur autorisé » pourrait être interprétée trop largement et ouvrir un accès de support transversal aux profils ou sauvegardes sans garde-fou vérifiable.

**Correction proposée :** ajouter des exigences minimales de moindre privilège, motif obligatoire, portée limitée, accès temporaire, journal inviolable/consultable et revue périodique. Soumettre toute capacité d'accès au contenu privé à un arbitrage explicite du propriétaire. Ne pas inventer de rôle fournisseur.

### IDP-REV-05 — Majeur — Compatibilité et refus des clients obsolètes non définis

**Sources :** contrat principal §5 et §9 ; modèle de menaces TH-IDP-06 ; contrat client/service §26.1.

**Preuve :** le contexte d'autorisation peut contenir les versions client, schéma et contenu « lorsque la compatibilité conditionne l'opération ». Le modèle de menaces TH-IDP-06 exige une version minimale/compatibilité et le refus des versions interdites. Le contrat principal ne définit ni politique de version minimale, ni opérations interdites aux clients obsolètes, ni comportement de mise à niveau/récupération.

**Conséquence :** un client ancien ou compromis pourrait continuer à soumettre des opérations sensibles si les services ne disposent pas d'une règle contractuelle de refus explicite. L'exigence de version est actuellement conditionnelle et trop générale.

**Correction proposée :** définir une politique de compatibilité côté service : version déclarée non fiable, version minimale par opération ou contrat, réponse de mise à niveau et exceptions de récupération strictement limitées. Les seuils et calendriers restent à arbitrer.

### IDP-REV-06 — Majeur — Quota des profils dépend d'une politique de cycle de vie encore ouverte

**Sources :** contrat principal §4.3 et §9 ; persistance §§3.2 et 8 ; contrat client/service §15.2.

**Preuve :** le quota atomique de trois profils actifs est répété de façon cohérente. Cependant, le contrat principal indique que les profils supprimés, archivés ou en récupération doivent être comptabilisés selon une politique explicite à définir. La persistance ne tranche pas non plus la durée de récupération, la suppression différée ou la rétention.

**Conséquence :** le quota ne peut pas être implémenté sans ambiguïté pour les cas de suppression en attente, restauration, archivage et création simultanée. Selon la règle choisie, un compte pourrait obtenir une quatrième place ou rester bloqué sans explication.

**Correction proposée :** faire arbitrer une machine d'états et une table de comptabilisation : états comptés dans le quota, transition libérant une place, conditions de restauration, concurrence suppression/création et comportement à la fin de la période de récupération. Garder la politique produit au propriétaire.

### IDP-REV-07 — Majeur — Protection des journaux et preuves d'audit à préciser

**Sources :** contrat principal §7 ; modèle de menaces TH-OPS-02 ; contrat client/service §26.4 ; traçabilité §9.

**Preuve :** le contrat interdit de journaliser mots de passe, jetons, secrets de renouvellement et sauvegardes complètes et demande de restreindre l'accès aux journaux, définir leur rétention et protéger leur intégrité. TH-OPS-02 vise également les exports et artefacts, et demande classification, minimisation, masquage et rétention limitée. Le contrat ne définit pas les événements minimaux d'accès opérateur, la protection contre altération/suppression, ni les preuves de revue des accès.

**Conséquence :** une investigation après accès indu ou révocation défaillante pourrait manquer de traces fiables ; inversement, des journaux trop riches pourraient devenir une source secondaire de fuite.

**Correction proposée :** préciser un schéma d'audit minimal (acteur/service, compte/profil pseudonymisés selon besoin, opération, décision, motif, corrélation, horodatage serveur), contrôle d'accès, intégrité, rétention et revue. Ne pas journaliser les secrets ni le contenu complet des campagnes.

### IDP-REV-08 — Mineur — Traitement des identifiants et parcours de récupération à rendre plus explicite

**Sources :** contrat principal §§1, 4.1 et 9 ; modèle de menaces TH-IDP-04/05.

**Preuve :** le contrat décrit les identifiants comme opaques et laisse ouverts le fournisseur, la récupération et l'association/dissociation. Il ne décrit pas les garanties métier minimales de récupération après perte de tous les facteurs, de changement d'adresse ou de suspicion de compromission.

**Conséquence :** les parcours de récupération pourraient diverger entre Web et Android ou devenir un chemin de contournement des règles normales d'authentification.

**Correction proposée :** ajouter une spécification séparée de récupération et de liaison avec états, preuves, délais, notifications, révocation des sessions existantes et protections anti-énumération. Le fournisseur et les facteurs restent ouverts.

### IDP-REV-09 — Mineur — Portée de l'idempotence et des préconditions de version à harmoniser par opération

**Sources :** contrat principal §5 ; contrat client/service §§15.3–15.4 et §26.1 ; persistance §§4, 6–7.

**Preuve :** les contrats exigent une identité d'opération stable et une précondition de version « lorsque nécessaire », et décrivent un statut durable pour les reprises. Ils ne donnent pas encore une matrice exhaustive indiquant quelles mutations de compte, installation, profil et session exigent une version attendue, ni la durée de conservation du résultat d'idempotence.

**Conséquence :** des implémentations distinctes pourraient dédupliquer correctement certaines opérations mais pas d'autres, ou expirer trop tôt une clé alors qu'un client reprend une commande ancienne.

**Correction proposée :** compléter ultérieurement une matrice opération → clé d'idempotence → précondition → statut consultable → durée de conservation → comportement après expiration. La durée doit dépendre des risques et coûts et reste à décider.

### IDP-REV-10 — Observation — Chaîne de livraison hors du contrat d'identité

**Sources :** modèle de menaces TH-OPS-03 ; contrat principal §§7 et 10 ; plan d'architecture §21.

**Preuve :** TH-OPS-03 identifie la compromission de la chaîne de build ou d'une dépendance, mais le contrat d'identité ne précise pas de contrôles de provenance, de dépendances ou de publication. Le plan d'architecture rappelle que ces preuves restent non réalisées.

**Conséquence :** un client ou service compromis peut contourner les garanties métier même si les clauses d'autorisation sont cohérentes. Il s'agit d'un risque transversal, pas d'un défaut propre au modèle compte/profil.

**Correction proposée :** conserver ce sujet dans le dossier sécurité/chaîne de livraison correspondant : provenance des builds, dépendances contrôlées, séparation des secrets, revue et processus de publication. Ne pas dupliquer cette spécification dans le contrat d'identité.

### IDP-REV-11 — Observation — Sécurité Wi-Fi/Bluetooth local explicitement hors périmètre

**Sources :** modèle de menaces, introduction et §7 ; matrice des domaines §§2 et 4.

**Preuve :** le modèle de menaces identité/profils exclut expressément la sécurité du réseau local Android Wi-Fi/Bluetooth et demande une analyse distincte.

**Conséquence :** la revue présente ne peut pas conclure à la sûreté de l'admission locale, de l'usurpation d'hôte, du rejeu ou de la confidentialité sur ce canal. Cela n'est pas une contradiction : c'est une frontière de périmètre assumée.

**Correction proposée :** maintenir une revue de sécurité locale distincte avant toute validation pratique de cette fonctionnalité. Ne pas considérer la présente revue comme couvrant ce risque.

## 4. Couverture des 20 menaces du modèle de sécurité

Légende : **Partielle** signifie que le principe est présent, mais qu'une règle, une politique ou une preuve manque ; **Documentée** signifie que le contrôle conceptuel est identifiable, sans preuve d'implémentation.

| Menace | Couverture dans le contrat et les documents liés | Évaluation |
|---|---|---|
| TH-IDP-01 — vol/rejeu de session | Session révocable, renouvellement par preuve valide, rotation/réutilisation à spécifier ; pas de mécanisme concret | Partielle — IDP-REV-03 |
| TH-IDP-02 — révocation non propagée | Contrôle au point d'effet et propagation exigée, mais délai et opérations en vol non tranchés | Partielle — IDP-REV-03 |
| TH-IDP-03 — confusion compte/profil/installation | Identifiants distincts, session liée au compte, appartenance vérifiée à chaque accès | Documentée |
| TH-IDP-04 — énumération | Réponses publiques uniformes évoquées ; limitation de débit et parcours de récupération insuffisamment contractualisés | Partielle — IDP-REV-02/08 |
| TH-IDP-05 — liaison frauduleuse | Liaison après authentification et association révocable ; preuve récente, notification et révocation insuffisamment précisées | Partielle — IDP-REV-01 |
| TH-IDP-06 — client obsolète/compromis | Versions client mentionnées si compatibilité requise ; politique de refus absente | Partielle — IDP-REV-05 |
| TH-PRO-01 — accès direct par changement d'identifiant | Contrôle d'appartenance obligatoire à chaque lecture/écriture | Documentée |
| TH-PRO-02 — quota contourné par concurrence | Quota atomique et test futur de concurrence explicitement définis | Documentée au niveau conceptuel ; politique d'états ouverte — IDP-REV-06 |
| TH-PRO-03 — suppression/renommage mauvais profil | Identifiant immuable, confirmation et propriété vérifiée ; isolation des profils | Documentée |
| TH-PRO-04 — fuite par présence/notification | Liste blanche, projections distinctes et absence d'accès à la campagne | Documentée |
| TH-SAV-01 — mauvaise cible de sauvegarde | Vérification compte/profil/lignée/révision parente | Documentée |
| TH-SAV-02 — rejeu de promotion | Identifiant d'opération stable, statut consultable et idempotence | Documentée conceptuellement ; durée de conservation ouverte |
| TH-SAV-03 — rollback obsolète | Parenté et tête courante contrôlées ; restauration comme nouvelle révision | Documentée |
| TH-SAV-04 — sauvegarde partielle/corrompue | Candidate distincte, validation complète, promotion atomique et ancienne tête préservée | Documentée |
| TH-SAV-05 — import manipulé | Validation métier des champs sensibles ; empreinte non considérée comme preuve de légitimité | Documentée conceptuellement ; validation métier à détailler |
| TH-SAV-06 — écritures concurrentes multi-appareils | Contrôle de parenté, conflit explicite, pas de last-write-wins aveugle | Documentée conceptuellement ; tests futurs |
| TH-SAV-07 — export vers mauvais profil | Contrôle source/cible, aperçu, séparation des lignées et absence de secrets dans l'export | Documentée conceptuellement |
| TH-OPS-01 — privilèges opérateur excessifs | Accès limité/journalisé mentionné ; temporalité, motif et revue non précisés | Partielle — IDP-REV-04 |
| TH-OPS-02 — secrets dans journaux/exports | Interdictions de journaliser les secrets et minimisation présents ; intégrité et audit incomplets | Partielle — IDP-REV-07 |
| TH-OPS-03 — chaîne de build compromise | Menace et contrôles proposés dans le modèle ; pas de rattachement détaillé au contrat d'identité | Partielle, risque transversal — IDP-REV-10 |

**Bilan :** aucune des 20 menaces n'est totalement ignorée dans le corpus documentaire. Plusieurs restent toutefois seulement partiellement traduites en exigences contractuelles, en particulier les menaces d'identité et d'exploitation. Les statuts « Documentée » ne signifient jamais « contrôlée en production ».

## 5. Couverture des cas de contrôle ID-AUTH-01 à ID-CONC-01

| Cas | Résultat attendu | Couverture documentaire | Évaluation / preuve future |
|---|---|---|---|
| ID-AUTH-01 — requête sans session valide | Refus sans divulgation | Contrat principal §§2, 4.2 et 6 ; client/service §26.1 | Documenté ; test d'accès anonyme requis |
| ID-AUTH-02 — compte A demande profil B | Refus équivalent à non accessible | Contrat principal §4.2 ; client/service §26.1 | Documenté ; test croisé inter-comptes requis |
| ID-AUTH-03 — falsification compte/propriétaire | Identité issue de la session | Contrat principal §§2 et 4.1 ; client/service §26.1 | Documenté ; test de falsification de charge utile requis |
| ID-PROF-01 — quatrième profil | Refus atomique | Contrat principal §4.3 ; persistance §3.2 | Documenté ; test de frontière quota requis |
| ID-PROF-02 — deux créations concurrentes | Une seule acceptée si une place reste | Contrat principal §4.3 ; client/service §15.2 | Documenté ; test concurrentiel requis |
| ID-PROF-03 — répétition même opération | Un seul profil | Contrat principal §4.3 et §5 ; client/service §15.2 | Documenté ; test de rejeu après réponse perdue requis |
| ID-PROF-04 — suppression d'un profil | Profils voisins inchangés | Contrat principal §4.4 ; persistance §3.2 | Documenté ; test d'isolation requis |
| ID-SESS-01 — session révoquée | Refus selon propagation définie | Contrat principal §§2 et 4.6 ; client/service §26.3 | Partiel ; délai, propagation et opérations en vol à arbitrer |
| ID-SESS-02 — installation révoquée ouvre une session | Refus | Contrat principal §4.5 ; client/service §§15.1 et 26.3 | Documenté conceptuellement ; test de révocation requis |
| ID-PRIV-01 — présence demande donnée de campagne | Aucune donnée privée | Contrat principal §§2 et 3 ; client/service §26.2 ; modèle compte/profil §6 | Documenté ; inspection réponses/événements/notifications requise |
| ID-CONC-01 — deux modifications concurrentes | Conflit explicite ou sérialisation cohérente | Contrat principal §5 ; client/service §15.3 ; persistance §§6–7 | Documenté ; test multi-appareils/concurrence requis |

Les cas ci-dessus sont des exigences de validation futures. Aucun n'a été exécuté dans le cadre de cette mission.

## 6. Contradictions entre documents

**Aucune contradiction normative majeure n'a été identifiée** entre les huit documents examinés sur les invariants centraux.

Les rapprochements suivants sont cohérents :

- **Compte et profil :** le contrat principal §§1–2 correspond au modèle compte/profil §§2–4 et à la matrice des domaines §2.
- **Quota :** le maximum de trois profils et son atomicité sont cohérents entre contrat principal §4.3, client/service §§15.2 et 26.2, persistance §3.2 et matrice des domaines §2.
- **Révocation :** la séparation entre révocation d'installation/session et suppression du compte/profil est cohérente ; seule la politique de propagation et de course reste ouverte.
- **Sauvegarde :** la vérification de propriété, lignée, parent, intégrité, candidate, idempotence et promotion sont alignées entre contrat client/service §26.2 et persistance §§4, 6–7.
- **Présence parallèle :** le refus d'accès aux données privées est cohérent entre contrat principal §2.10, client/service §26.2, modèle compte/profil §6 et matrice de domaines §8.

Les réserves de cette revue sont donc des **lacunes de précision, de décision ou de couverture**, pas des règles contradictoires déjà écrites.

## 7. Arbitrages à demander au propriétaire

1. Quelle preuve récente et quel niveau de confirmation doivent être exigés pour lier/délier une identité ou enregistrer un nouvel appareil ?
2. Quelle politique publique d'anti-énumération et de limitation de débit s'applique aux parcours connexion/récupération/liaison ?
3. À quel moment exact une révocation prend-elle effet vis-à-vis d'une mutation déjà engagée ?
4. Quel périmètre d'accès au support est autorisé, avec quelles conditions de justification, durée, approbation et audit ?
5. Quelle politique de version minimale s'applique aux opérations sensibles depuis Web et Android ?
6. Quels états de profil consomment une place parmi les trois : suppression en cours, archivé, récupération, suppression différée ?
7. Quelle politique de rétention des statuts d'idempotence et journaux d'audit est attendue ?
8. Quels parcours de récupération de compte doivent être pris en charge et quelles protections sont obligatoires ?

Aucun fournisseur d'identité, backend, protocole, format de jeton ou seuil chiffré n'est recommandé par cette revue.

## 8. Preuves pratiques nécessaires ultérieurement

Ces preuves ne sont **pas autorisées ni exécutées** par la présente mission. Après arbitrage et GO pratique distinct, le plan de validation devrait au minimum couvrir :

- tests d'autorisation objet/IDOR entre comptes, profils, installations et sessions ;
- falsification des identifiants dans les corps de requêtes, paramètres et événements ;
- liaison/déliaison d'identité, récupération de compte et ajout d'appareil ;
- limitation de débit et résistance à l'énumération sur les parcours publics ;
- révocation de sessions/installations, propagation entre services et course avec mutations en vol ;
- créations concurrentes à la frontière du quota et répétitions idempotentes ;
- conflits d'écriture multi-appareils, rejeu, rollback, corruption, import/export et restauration ;
- inspection des réponses de présence, invitations, notifications, erreurs, journaux et diagnostics pour détecter les fuites ;
- revue des accès opérateur, traces d'audit, artefacts de build et provenance des dépendances ;
- tests Web et Android sur les versions clientes autorisées et refus des versions obsolètes.

La sécurité du réseau local Android Wi-Fi/Bluetooth demeure hors périmètre et nécessite une analyse distincte.

## 9. Documents et versions examinés

Tous les documents ci-dessous ont été lus sur la branche `main` pendant cette revue. Les SHA indiqués sont les SHA de blob des versions effectivement consultées.

| Document | SHA blob |
|---|---|
| `docs/architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` | `eeec066096c3a45294042dfbe8733d4bf1aadd24` |
| `docs/architecture/IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` | `d65a643742da52fa4bd5b87c8558ce224dc8da2b` |
| `docs/architecture/CLIENT_SERVICE_CONTRACTS.md` | `63d83c01b62ec3a476a1a959732ba9ed6f692b37` |
| `docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` | `9e83ae4a34b361c5ef8101017b05c31adac1c25f` |
| `docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` | `f86e275a2ac5917b60ead7597f5d7c3064f86298` |
| `docs/architecture/REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` | `97c41911fa87ce31c2e6d34407b2d8f27200bcb5` |
| `docs/architecture/ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` | `b91c544d4258f33f52abf470a745d501952ca15a` |
| `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md` | `ad381d7d95ccc2a526b2fffa7a88e7fb271a5c18` |

La note de mission consultée est `docs/coordination/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW_MISSION.md`, blob `9da24b28287cfd6c3611c051c8d2d7dbdea04111`.

Le fichier cible `docs/architecture/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md` était absent de `main` avant la création de ce rapport.

## 10. Limites et déclaration de non-exécution

Cette revue est une analyse documentaire des textes et de leur cohérence croisée.

N'ont pas été réalisés : implémentation, configuration d'un fournisseur, revue de code, analyse dynamique, test d'intrusion, fuzzing, test de charge, test de concurrence, POC, déploiement ou essai sur navigateur/appareil. Aucune session, sauvegarde, identité ou donnée utilisateur réelle n'a été manipulée.

Les contrôles décrits dans les documents restent des exigences conceptuelles. Les décisions ouvertes restent à l'arbitrage du propriétaire. Cette revue ne modifie aucun contrat source, ne valide pas techniquement l'architecture et n'active pas les missions 16 à 28.

**Fin de mission IA2 :** après remise de ce rapport, IA2 s'arrête et attend une nouvelle instruction explicite.

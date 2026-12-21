# Modèle d'autorité des combats en ligne et validation du résultat

**Projet :** Pokémon Sunset Arise  
**Statut :** recommandation d'architecture soumise à arbitrage ; non approuvée définitivement, non implémentée et non testée.  
**Portée :** combats en ligne Web/Android, en particulier les combats compétitifs ou donnant des récompenses persistantes.  
**Références :** BATTLE_SERVICE_INTERSERVICE_CONTRACT.md, CLIENT_SERVICE_CONTRACTS.md §5.5, §15.6 et §20, PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md.

## 1. Recommandation synthétique

Retenir comme cible de conception **un combat autoritaire côté serveur** pour tout match en ligne officiel, compétitif ou produisant des récompenses persistantes.

Dans la référence provisoire GDevelop + Nakama :
- **Nakama** reste le candidat pour l'identité, l'admission, les droits, l'association compte/profil et la coordination de session ;
- un **Battle Authority** logique unique possède l'état vivant du match, l'ordre des commandes, l'aléatoire faisant autorité, la résolution et le résultat ;
- si Pokémon Showdown est retenu, le Battle Authority est hébergé dans un **service Node.js séparé** qui exécute le simulateur compatible ; Nakama ne devient pas une seconde autorité de combat ;
- le **domaine de profil** vérifie l'éligibilité et applique les conséquences persistantes une seule fois. Il ne simule pas le match et ne délègue pas cette écriture au client.

Cette recommandation ne choisit pas encore l'hébergement physique, le transport, le fournisseur final ni Showdown comme moteur définitif. « Battle Authority » désigne une responsabilité logique unique ; elle pourrait être hébergée autrement si la solution technique retenue respecte les mêmes invariants.

## 2. Comparaison des modèles d'autorité

| Modèle | Avantages | Risques / coûts | Appréciation Sunset Arise |
|---|---|---|---|
| Serveur autoritaire | Une source de vérité ; actions et aléatoire contrôlés ; résultat et récompenses vérifiables ; clients Web/Android légers | Coût d'hébergement, latence réseau, disponibilité et charge à gérer | **Recommandé** pour les combats en ligne officiels et récompensés |
| Simulation déterministe côté clients avec vérification | Réduit potentiellement le calcul serveur ; peut réduire certains échanges réseau | Tous les clients doivent partager exactement règles, données, versions et RNG ; triche, divergence, désynchronisation et vérification complète difficiles ; un vérificateur doit reconstruire et contrôler la partie | Non recommandé comme autorité par défaut ; à reconsidérer seulement si preuve de faisabilité et modèle anti-triche convaincant |
| Pair-à-pair / hôte joueur | Infrastructure serveur de match potentiellement réduite ; utile pour une session locale conviviale | Un participant contrôle potentiellement l'état, l'horloge ou l'aléatoire ; déconnexions et résultats contestables ; hôte non fiable | À réserver éventuellement aux combats amicaux/localisés sans récompense compétitive garantie, après arbitrage spécifique |
| Hybride (clients calculent, serveur arbitre) | Peut répartir une partie de la charge | Complexité de consensus, arbitrage, divergence et triche ; risque de double autorité si frontières floues | À ne pas retenir sans démonstration précise de l'autorité unique et des preuves vérifiables |

Le transport (WebSocket, HTTP, WebRTC ou autre) ne change pas cette conclusion : un canal pair-à-pair n'est pas une autorité de jeu.

## 3. Propriété des responsabilités

| Domaine | Propriétaire logique recommandé | Autorité et limites |
|---|---|---|
| Compte et session d'authentification | Service d'identité / backend (Nakama candidat) | Authentifie et révoque ; ne choisit pas les actions du combat |
| Admission du profil et de l'équipe | Domaine de profil / orchestration | Vérifie propriété, format, disponibilité et admissibilité ; fournit un instantané d'équipe versionné |
| Session et présence de match | Orchestration (Nakama candidat) | Crée la session, associe les joueurs, relaie les états ; ne maintient pas un second état de simulation faisant autorité |
| État vivant du combat | **Battle Authority unique** | Seul composant autorisé à accepter l'ordre des actions, maintenir l'état, produire les événements et déterminer la fin |
| Simulation Pokémon | Simulateur exécuté derrière Battle Authority | Résout les règles versionnées ; n'écrit jamais directement dans les profils |
| Récompenses et progression persistante | Domaine de profil / service de résultat | Vérifie le résultat et applique les changements persistants au plus une fois |
| Affichage | Clients Web/Android | Affichent l'état reçu ; toute animation prédictive reste provisoire et réconciliée avec le serveur |

**Règle anti-double-autorité :** Nakama peut être le plan de contrôle et de coordination, mais il ne doit pas simultanément ordonner les mêmes commandes comme maître de match si le Battle Authority Node.js possède l'état vivant. Un seul propriétaire est enregistré par battle_id.

## 4. Cycle d'un match autoritaire

### 4.1 Admission et gel des données d'entrée
1. Les joueurs s'authentifient et demandent une session.
2. Le backend vérifie le compte, le profil, l'équipe, les droits, les restrictions et le format.
3. Le service crée un instantané d'entrée immuable pour le match : identifiants de participants/profils, équipes admises, format, règles, données et versions.
4. Le Battle Authority initialise le match à partir de cet instantané et reçoit un identifiant de session autorisé.
5. Les clients reçoivent le battle_id, les règles/version de match et leur rôle. Ils ne peuvent pas remplacer l'instantané après le début.

### 4.2 Actions, tours et ordre
- Le client transmet une **intention** (choix de capacité, cible, changement, choix de remplacement), jamais un état HP/statistique/résultat calculé.
- Chaque commande porte une identité stable, un participant, un tour/numéro de séquence et la version de contrat.
- Le Battle Authority contrôle l'identité, le rôle, la fenêtre de décision, la légalité de l'action, les doublons et l'ordre.
- Dans un combat au tour par tour, le modèle cible est d'accepter les choix de tous les participants pour la fenêtre concernée, puis de résoudre le tour côté serveur selon les règles et priorités. Les règles exactes de délai, égalité et abandon restent à préciser.
- Le générateur aléatoire faisant autorité est contrôlé côté serveur. Les événements aléatoires nécessaires à l'audit/reprise sont conservés de manière sûre ; le client ne choisit pas la graine ou le résultat.
- Le serveur publie les événements et l'état de référence avec séquence monotone. Les clients ignorent les événements périmés et se resynchronisent à partir de l'état serveur.
- L'appel au simulateur est déclenché par des commandes/tours complets ou une file asynchrone adaptée ; aucune dépendance à un appel réseau bloquant sur chaque tick de boucle temps réel n'est admise par défaut.

### 4.3 Fin du combat et résultat
1. Le Battle Authority termine le match selon les règles, y compris abandon, délai ou déconnexion si la politique les reconnaît.
2. Il produit un résultat structuré et versionné : battle_id, result_id, participants, vainqueur/issue, motif de fin, versions des règles/données/simulateur, séquence finale et référence d'audit.
3. Le service de résultat vérifie l'origine interne autorisée, la session, les participants, les versions, l'état final et l'absence d'un commit antérieur.
4. Le domaine de profil calcule ou vérifie les conséquences autorisées par le type de combat.
5. Il applique les changements persistants dans une opération métier atomique ou récupérable et enregistre result_id comme consommé.
6. Toute répétition retourne le statut déjà enregistré ; aucune seconde récompense, dépense ou progression n'est appliquée.
7. Le client reçoit le résultat officiel après confirmation du commit ou un statut explicite « résultat en attente de validation ».

Le client, le service de présence et le simulateur ne peuvent pas écrire directement les récompenses, monnaies, inventaires, classements ou sauvegardes.

## 5. Résultat : preuve, intégrité et contestation

- Les appels Battle Authority → service de résultat doivent être authentifiés service-à-service et autorisés pour le battle_id correspondant.
- Un identifiant aléatoire ou une signature isolée ne remplace pas les contrôles de session, de version, de participant et d'état.
- Le résultat doit référencer une trace d'événements ou un résumé d'audit suffisant pour investiguer une incohérence, sans conserver indéfiniment des données personnelles inutiles.
- Le service de profil doit vérifier qu'un result_id appartient au match et à la liste des profils autorisés ; un résultat fourni par un client est toujours refusé comme source d'autorité.
- Les classements et statistiques compétitives ne sont mis à jour qu'après validation du résultat officiel.
- Une procédure de contestation doit permettre de retrouver le statut et les métadonnées utiles, sans donner au joueur la possibilité de réécrire le résultat.
- Les durées de conservation, accès aux traces et procédure de recours sont des décisions ouvertes.

## 6. Reprise, déconnexion et redémarrage

| Événement | Comportement cible |
|---|---|
| Client déconnecté avant d'envoyer son choix | Appliquer la politique de délai/abandon du format ; aucun choix client inventé |
| Client déconnecté après accusé de réception | Le serveur conserve la commande et poursuit selon les règles ; à la reconnexion, renvoie état et séquence courants |
| Commande répétée | Même identifiant = même statut/résultat, aucune double action |
| Commande hors séquence ou périmée | Rejet typé et resynchronisation |
| Battle Authority redémarre | Récupérer état depuis snapshots/journal durable ou déclarer le match irrécupérable selon une politique explicite ; ne jamais reconstruire à partir d'un client non fiable |
| Résultat produit, commit profil non confirmé | Interroger/rejouer idempotemment le commit avec le même result_id |
| Commit réussi, accusé perdu | Retourner le résultat déjà commité |
| Deux participants se déconnectent | Une seule issue est déterminée selon la politique de délai/abandon du match |
| Résultat tardif d'un match expiré | Refusé, sauf reprise explicitement autorisée et liée à la session originale |

Le choix entre journal d'événements, snapshots et stockage de l'état complet est technique et reste ouvert. Le besoin est que la séquence et le résultat puissent être récupérés sans accepter une version client comme source de vérité.

## 7. Combats amicaux, locaux et compétitifs

- **Online officiel/compétitif ou récompensé :** Battle Authority côté serveur obligatoire selon la recommandation.
- **Combat amical en ligne :** même autorité serveur recommandée pour la cohérence ; des règles de déconnexion/récompense peuvent être plus souples, mais le résultat officiel reste serveur.
- **Hôte local Android Wi-Fi :** sujet séparé de NET-06. Un hôte joueur ne doit pas devenir automatiquement autorité de compte ou de sauvegarde. Si un mode local sans serveur est retenu, il doit être identifié comme session de confiance limitée ; les résultats non vérifiables ne doivent pas octroyer de récompenses compétitives ou modifier des classements.
- **Bluetooth :** reste optionnel et ne confère aucun privilège d'autorité.
- **Campagne solo :** les combats de campagne sont résolus localement selon les règles du jeu ; leurs sauvegardes suivent les règles de synchronisation et de validation du profil. Ce cas n'est pas assimilé à un match PvP officiel.

## 8. Exigences spécifiques à Sunset Arise

Le Battle Authority doit exécuter les règles de combat versionnées issues des spécifications B1–B8 et des décisions validées, notamment :
- combats simples, doubles et formats spéciaux ;
- calculs de niveaux adaptatifs, Dominants et restrictions propres aux rencontres ;
- IA adverse et règles de sélection d'action ;
- Méga-Évolution et Primo-Résurgence ;
- absence de Téracristallisation ;
- calculs d'EXP, EV et récompenses ;
- objets, capacités, talents, formes et données d'équipe exacts du match.

Le moteur ne doit pas substituer silencieusement un format standard Showdown aux règles personnalisées. Le profil fournit un instantané versionné ; le simulateur ne consulte pas librement les sauvegardes pendant la résolution.

## 9. Décisions encore requises

| Décision | Proposition | Statut |
|---|---|---|
| Autorité des matchs en ligne officiels | Serveur autoritaire | Recommandation, arbitrage propriétaire requis |
| Emplacement logique de l'autorité | Battle Authority dédié ; Node.js séparé si Showdown retenu | Recommandation conditionnelle |
| Rôle Nakama | Identité, admission, orchestration/coordination, relais ; pas seconde autorité de simulation | Recommandation conditionnelle |
| Simulateur | Showdown adapté ou autre moteur conforme B1–B8 | Ouvert |
| Persistance de l'état vivant | Journal/snapshot ou mécanisme équivalent récupérable | Ouvert |
| Délais, abandon et reconnexion | Politique par format | Ouvert |
| Politique de résultat par type de match | Amical, classé, campagne, récompensé | Ouvert |
| Conservation et contestation | Traces minimales et durée à définir | Ouvert |
| Hôte local Android | Mode limité, non compétitif par défaut | Recommandation à arbitrer séparément |
| Capacité, latence et coût | À mesurer sur appareils/réseaux cibles | Non mesuré |

## 10. Critères avant toute validation pratique

Avant tout POC ou test autorisé, il faudra au minimum :
1. approbation propriétaire du modèle d'autorité et du périmètre de récompenses ;
2. simulateur et versions B1–B8 identifiés ;
3. propriétaire unique de l'état par match et flux d'admission documentés ;
4. contrat de commandes, séquences, RNG et délais défini ;
5. authentification interservices et contrôle d'accès spécifiés ;
6. mécanisme de reprise du match et du résultat spécifié ;
7. commit profil idempotent et règles de récompense documentés ;
8. séparation vérifiable entre état de match et données persistantes ;
9. scénarios de déconnexion, redémarrage, répétition et résultat tardif préparés ;
10. seuils de performance, charge et coût approuvés par le propriétaire.

## 11. État

**Travail documentaire effectué :** comparaison des modèles, recommandation de serveur autoritaire, séparation des responsabilités et flux de résultat/reprise.

**Non effectué :** choix final approuvé, code, service, schéma API, intégration Showdown/Nakama, mesure de latence, test anti-triche, POC, benchmark ou déploiement.

**Limite :** cette recommandation n'est pas une décision du propriétaire et n'autorise aucune activité pratique. La mission IA2 B reste en attente d'un GO distinct.


## 12. Références documentaires complémentaires P2.10

Le contrat opérationnel détaillé est maintenu dans `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`. La cohérence entre ce contrat, les frontières interservices, la persistance et B1/B4 est examinée dans `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md`. Les fixtures source-dérivées B1/B4 figurent dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` et le catalogue CR-10.

La formule des niveaux Primas est déjà approuvée dans B1 §§5.1, 5.3 et 9 ; les cas N=97–100 sont documentés. Les propositions B4 sur les arrondis Multi Exp restent soumises au propriétaire. Ces précisions documentaires ne changent pas le statut de recommandation du modèle d'autorité serveur ni n'autorisent une validation pratique.

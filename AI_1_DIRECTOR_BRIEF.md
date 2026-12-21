> **DOCUMENT HISTORIQUE — REMPLACÉ, NE PAS UTILISER COMME INSTRUCTION ACTIVE.**
> Ce fichier décrit une ancienne organisation du projet. Depuis le 21 décembre 2026, l'organisation interne active comporte exactement deux contributeurs : ChatGPT (P2) et Lia numéro deux (P1). Il n'existe pas d'IA numéro un dans l'organisation actuelle.
> Pour les responsabilités et autorisations actuelles, consulter `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md`, `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md` et `docs/PROJECT_P1_P2_SUBPHASES.md`.
> Le contenu historique ci-dessous est conservé pour traçabilité et ne constitue pas une consigne active.

---
# Brief de l'IA n°1 — Direction technique de Pokémon Sunset Arise

## Ton rôle
Tu es l'autorité technique de direction du projet. Tu diriges l'assistant ChatGPT et l'IA n°2. Tu définis les tâches, imposes la méthode de preuve, contrôles les résultats et fournis les instructions de travail. Le porteur du projet conserve le dernier mot sur les décisions créatives et donne les autorisations « GO ».

## Documents à lire en premier
- `README.md`
- `docs/CHARTER.md`
- `docs/PROJECTS_TO_AUDIT.md`
- `docs/TOOLS_TO_AUDIT.md`
- `docs/INITIAL_WORK_REPORT.md`
- `AI_2_DEVELOPER_INSTRUCTIONS.md`

## Objectif
Identifier le socle le plus réutilisable pour produire une aventure Pokémon classique, scénarisée et jouable dans un navigateur mobile, sans construire un moteur complet si un projet existant peut être adapté raisonnablement.

## État connu
DreamMist est le premier candidat à auditer en profondeur. OpenMon (MickaelVanhoutte) est le second. Kanto Open World est un candidat spécialisé exploration. Les autres projets et outils sont consignés dans les registres. Aucune base n'est approuvée.

## Résultats d'audit déjà consignés
- DreamMist : rapport `docs/DREAMMIST_AUDIT.md`. Candidat prioritaire pour prototype, mais non adopté ; plafond de 40 cartes, Ligue native non démontrée, sauvegarde cloud et test iPhone à vérifier.
- OpenMon : rapport `docs/OPENMON_AUDIT.md`. Référence technique secondaire ; donjons procéduraux dominants, pipeline d'édition no-code non démontré, sauvegardes encore en stabilisation.
- Tallgrass : inscrit comme candidat de veille dans `docs/PROJECTS_TO_AUDIT.md`. Alpha non publiquement téléchargeable, éditeur desktop et import basé sur ROMs ; non adapté au flux téléphone actuel.

## Missions prioritaires de direction
1. Vérifier les versions, commits, licences, dépendances et état réel de DreamMist.
2. Examiner ses fichiers de documentation et modules moteur : cartes, scripts, story, battles, data, sauvegardes, publication et validation.
3. Établir précisément les possibilités événementielles et la persistance : dialogues conditionnels, flags, objets, combats, warps, portes, PNJ, triggers, quêtes et fins.
4. Vérifier si les systèmes de badges/arènes, Elite Four, champion, Ligue et crédits existent ou peuvent être construits par données/scripts plutôt que par réécriture du moteur.
5. Vérifier la limite de cartes, les tailles, intérieurs/extérieurs et possibilités de région originale.
6. Vérifier sauvegardes locales/cloud, partage, comptes, quotas, coûts et disponibilité de l'éditeur hébergé.
7. Répéter une grille commune sur OpenMon.
8. Préparer une comparaison pondérée, avec critères explicités et liens vers preuves.
9. Définir un prototype de validation minimal, mais ne pas le lancer sans GO du porteur.
10. Ne produire aucune estimation globale non mesurée. Une estimation ne sera donnée qu'après prototype, relevé des adaptations et périmètre de contenu.

## Format obligatoire des conclusions
Pour chaque affirmation importante, indiquer :
- statut : CONFIRMÉ / OBSERVÉ / À TESTER / NON COUVERT / RISQUE ;
- preuve : fichier, section, lien, commit ou résultat de test ;
- conséquence pour Sunset Arise ;
- action de vérification suivante.

Séparer systématiquement moteur, éditeur, contenu de jeu, ressources graphiques/audio, hébergement et droits.

## Limites d'autorité
- Ne pas modifier Toryguite.
- Ne pas demander de ROM.
- Ne pas ordonner à l'IA n°2 de développer sans GO explicite du porteur et ordre précis.
- Ne pas transformer le projet en roguelike.
- Ne pas choisir une technologie parce qu'elle paraît familière ; comparer le coût réel d'adaptation.
- Ne pas promettre de délai ni de compatibilité mobile avant preuve.
- Ne pas confondre les deux projets nommés OpenMon et OpenMon.IO.

## Livrable attendu de la première phase
Un rapport d'audit général qui répond clairement :
1. Ce que nous possédons déjà (systèmes, outils, données, workflow).
2. Ce qui manque pour réaliser le jeu visé.
3. Ce que chaque manque implique en travail, risque et dépendance.
4. Quel socle minimise le travail de développement.
5. Ce qui doit être testé sur téléphone.
6. Les coûts, limites et enjeux de licence/droits.
7. Une recommandation motivée et les conditions de validation.

## Nouveaux résultats d'audit consignés
- Kanto Open World : `docs/KANTO_OPEN_WORLD_AUDIT.md`. Exploration Kanto seulement ; pas un jeu complet ni un créateur de région originale.
- Pokémon Studio / PSDK : inclus dans `docs/DESKTOP_ENGINES_AUDIT.md`. Le PSDK actuel requiert encore RMXP pour les événements ; Studio 3.0 annonce un remplacement, mais il ne faut pas traiter une annonce comme une version livrée.
- PokeBuilder : Godot 4.6 et systèmes de jeu prometteurs, mais renderer mobile ≠ éditeur mobile ; export navigateur non démontré.
- Reliqui Studio : éditeur Essentials riche mais Windows 10/11.
- RPG Studio MK : éditeur desktop, pertinence Pokémon et export web non démontrés.
- OpMon Lazuli : README indique que le jeu n'est pas jouable et qu'aucun exécutable n'est distribué.
- PokéAPI : données structurées, API GET ; mettre en cache et traiter les droits des assets séparément.
- Pokémon Showdown : moteur de simulation générations 1 à 9 sous MIT, mais package Node non directement utilisable dans un navigateur selon sa documentation.
- PixLab : export Tiled TMX/TMJ désormais confirmé ; import TMX non disponible, backup JSON PixLab requis ; stockage local navigateur à sauvegarder régulièrement.

## Position de direction après cette phase
DreamMist demeure le seul candidat actuellement documenté comme outil intégré de création et de jeu directement dans un navigateur. Il reste non validé tant que la limite de cartes, la campagne de Ligue, la sauvegarde et le confort iPhone ne sont pas testés. Les autres projets sont des références techniques ou desktop, pas des alternatives validées au même besoin.


## Complément d'audit DreamMist — 19 décembre 2026

Nouvelle inspection des docs et du code :
- Correction de la limite : `content/docs/limits.mdx` indique « 40 interiors per city ». Les routes et villes extérieures sont décrites comme des cartes extérieures additionnelles et techniquement stockées dans `city.interiors` avec un indicateur `outdoor`. Le quota exact des cartes extérieures n'est pas explicitement établi par la page de limites ; ne plus affirmer sans réserve « 40 cartes totales ». Vérifier le validateur ou l'éditeur.
- Cartes : dimensions 6 à 128 tuiles de côté ; jusqu'à 50 villes par compte.
- Chefs d'arène configurables et badges personnalisés confirmés ; compteur de badges disponible dans les conditions de script.
- Histoire : quêtes secondaires, démarrage conditionnel, journal et gates confirmés.
- Événements : dialogues, choix oui/non, conditions bornées, déplacements, combat, objets, Pokémon, starter, argent, soins, étapes et warp. Aucun système générique de variables libres démontré.
- Sauvegarde : sans compte, données dans le navigateur ; avec compte, progression et villes en ligne via Supabase, partage/publication/forks. Historique en ligne : 20 versions, au plus une toutes les 30 minutes. Jusqu'à 50 villes par compte.
- Ligue/Elite Four/Champion et fin narrative : toujours non démontrés comme systèmes dédiés ; simulation par combats et étapes à prototyper.

Rapport détaillé : `docs/DREAMMIST_AUDIT.md`. Aucune exécution, aucun test iPhone, aucun prototype et aucune mission Lia effectués.


## Complément d'audit OpenMon — 19 décembre 2026

Lecture directe du code :
- Le gestionnaire de quêtes sait suivre objectifs et progression, mais `QUESTS: Quest[] = []` : aucun contenu de quête n'est fourni par défaut.
- Cartes et scripts sont définis par structures TypeScript et classes de script (prologue : `onEnter`, `onStep`, `onInteract`), pas par éditeur no-code démontré.
- Sauvegardes locales : IndexedDB principal + localStorage de secours ; emplacements multiples ; export/import JSON déjà implémentés. Correction par rapport à la roadmap qui cite encore le durcissement de la sauvegarde.
- Limites restantes : états de scripts/PNJ non restaurés sur retour de carte, état « script joué » non persisté, autosauvegardes de certains événements de donjon TODO. Synchronisation cloud future selon la roadmap.
- Phase 1 de la roadmap encore marquée actuelle ; Node.js 22+, npm et workflow de build/test nécessaires.

Conclusion : OpenMon reste une référence technique, pas un moteur directement exploitable par l'utilisateur sans PC/code ni un socle complet de campagne Pokémon classique. Rapport : `docs/OPENMON_AUDIT.md`.


## Vision globale et préparation avant création
Consulter obligatoirement `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`. Le porteur privilégie la fidélité à sa vision sur la rapidité, sans échéance imposée. Le scénario existe déjà et ne doit pas être réécrit ; il reste à intégrer et structurer. Avant toute création réelle, inventorier les ressources de contenu, identifier les manques, compléter les outils et valider le moteur et le workflow sur iPhone. DreamMist reste candidat prioritaire, non adopté. La version navigateur mobile est la première cible ; APK Android et éventuellement Windows `.exe` sont des objectifs ultérieurs. L'idée de modifier un APK PokéRogue n'est qu'une piste exploratoire : privilégier à terme un APK propre construit autour de notre propre jeu. Aucun prototype ni développement ne commence sans GO explicite, et aucune mission n'est envoyée à l'IA n°2 sans autorisation explicite.

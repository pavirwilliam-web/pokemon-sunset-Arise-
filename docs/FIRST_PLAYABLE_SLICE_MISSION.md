# Mission : première tranche jouable de Pokémon Sunset Arise

> **Statut : mission enregistrée — développement non commencé.**
>
> Cette documentation conserve le périmètre autorisé par le propriétaire. Son enregistrement dans GitHub ne vaut pas démarrage de J0, J1 ou d'un déploiement. Le travail opérationnel attend une instruction explicite.

## 0. Rôle et autorisation

Tu es développeur senior TypeScript / Phaser 3 / Vite, à l'aise avec `@pkmn/sim`.

Dépôt : https://github.com/pavirwilliam-web/pokemon-sunset-Arise- (PUBLIC)

**GO DU PROPRIÉTAIRE :** j'autorise le développement, les tests et le déploiement d'une préversion, UNIQUEMENT dans le périmètre décrit ici. Ce GO prime, pour ce périmètre, sur la mention « aucun développement autorisé » du README et des registres.

Il n'autorise ni achat, ni backend, ni compte, ni multijoueur.

`AI_1_DIRECTOR_BRIEF.md` et `AI_2_DEVELOPER_INSTRUCTIONS.md` sont obsolètes : ignore-les.

## 1. Mon contexte

- Je pilote tout depuis un iPhone. Je ne peux rien installer ni lancer en local.
- Donc chaque étape jouable doit avoir une URL de préversion que j'ouvre dans Safari, déployée automatiquement (GitHub Actions + GitHub Pages ou équivalent gratuit).
- Parle-moi en français, simplement. Termine chaque étape par : ce que je dois tester sur mon téléphone, et ce que je dois décider.

## 2. Lecture du dépôt (ne charge PAS tout)

Le dépôt pèse environ 8,6 Go une fois extrait, pour environ 141 000 fichiers. Fais un clone partiel (`--filter=blob:none` + sparse-checkout). Lis, dans cet ordre :

1. `README.md`
2. `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md` (sections 1 à 3)
3. `docs/architecture/DECISION_MOTEUR_CLIENT_PHASER.md`
4. `docs/battle/SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md`
5. `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` (B1)
6. `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` (B2)
7. `docs/battle/GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` (B6)
8. `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` : notes canoniques et début (Unovar)

Consulte le reste seulement au besoin. Si deux documents se contredisent, signale-le : la décision propriétaire datée la plus récente prime.

## 3. Décisions figées

- TypeScript strict + Vite + Phaser 3. Aucun moteur « boîte noire ».
- Règles de combat : **GÉNÉRATION 9** (référence des documents B1 à B8). La direction artistique « Noir/Blanc » concerne le visuel, pas les mécaniques.
- Combat en SIMPLE, équipe de 6 maximum. La tranche utilise de petites équipes (1 à 3), sans créer de format 3v3.
- Navigateur mobile d'abord, en PORTRAIT. Android (Capacitor) : hors de cette mission.
- Sauvegarde locale uniquement.
- Versions des dépendances exactes (pas de `^`), surtout `@pkmn/*`.

## 4. Contenu exact de la tranche

Région de départ : Unovar (bible du scénario). Parcours complet :

1. Écran titre : Nouvelle partie / Continuer.
2. Cynthia donne le premier Pokémon (choix entre 3). Starters CONFIRMÉS : Bulbizarre (Plante), Ouisticram (Feu), Grenousse (Eau). Certains peuvent être marqués absents de la Gen 9 dans les données Showdown (statistiques présentes mais capacités manquantes ou filtrées). Vérifie les trois dès J2, avec leurs attaques par niveau, et dis-moi d'où viennent ces données.
3. Une ville + une courte route, avec hautes herbes.
4. Rencontres sauvages (3 espèces maximum, tirées des documents du projet ou marquées « provisoires »), avec capture et fuite.
5. Un point de soin.
6. Combat contre Luc à la sortie. Il prend le starter qui a l'avantage de type sur celui du joueur (Bulbizarre → Ouisticram, Ouisticram → Grenousse, Grenousse → Bulbizarre).
7. Victoire, défaite (retour au point de soin), XP, niveau, sauvegarde.

Aucun dialogue, nom ou événement inventé sans la mention « PROVISOIRE ». Toutes les espèces, équipes et cartes sont dans des fichiers de données, jamais en dur.

## 5. Hors périmètre

Méga, Primo, Téracristal, Dynamax, combats doubles, artisanat, économie, quêtes, Multi Exp complet, IA type Run & Bun, météo jour/nuit, multijoueur.

L'architecture ne doit pas les empêcher plus tard.

## 6. Architecture

- `src/core/battle` : logique pure (aucun import Phaser ni DOM)
- `src/core/game` : équipe, sac, XP, capture, rencontres, drapeaux
- `src/core/save` : sauvegarde versionnée
- `src/data` : espèces, rencontres, dialogues (JSON validés par schéma)
- `src/scenes`, `src/ui`, `src/input`
- `public/assets` : UNIQUEMENT les fichiers utilisés, avec `CREDITS.md`

### 6.1 Façade de combat (`BattleSession`)

Le simulateur attend les choix des DEUX camps avant de résoudre un tour. L'API doit suivre ce fonctionnement :

- `create({ teams, seed, opponentPolicy })`
- `getRequest(side)` : action attendue (attaque, changement, remplacement forcé, rien) avec les choix légaux (PP, piégeage, Pokémon K.O.)
- `submit(side, choice)` : `move | switch | item | capture | run` ; valide et refuse proprement un choix illégal
- événements typés et ORDONNÉS (dégâts, soin, statut, boost, météo, K.O., entrée, message, fin) que la scène rejoue un par un
- `getState()` : instantané en lecture seule
- résultat final : vainqueur, PV/PP/statuts restants, participants (pour l'XP)

Même graine + mêmes choix = même combat (rejouable). Aucun texte du protocole Showdown ne sort de `src/core/battle`.

### 6.2 Ce que Showdown ne fait pas

À coder dans `src/core/game`, avec tests :

- IA adverse simple (meilleure attaque selon les dégâts attendus, sans lire le choix du joueur ni les informations cachées) ;
- capture : formule Génération V SANS capture critique (voir B6) ;
- objets du sac (Potion, Poké Ball) : ils consomment le tour. Propose comment l'intégrer au simulateur et prouve-le par un test AVANT de continuer ;
- fuite, XP, montée de niveau, apprentissage d'attaque ;
- conservation des PV, PP et statuts entre deux combats.

### 6.3 Sauvegarde

Champ `saveVersion`, migration, écriture atomique avec copie de secours, sauvegarde auto + manuelle, export/import d'un fichier. Gère le cas où le stockage est vidé ou refusé (navigation privée).

### 6.4 Noms en français

Les identifiants internes restent ceux de Showdown (anglais). Une table de traduction donne les noms français des espèces, attaques, talents et objets ; les messages de combat sont en français. Cite la source des données.

## 7. Mobile et ressources

- Croix directionnelle tactile + bouton A/B ; clavier sur ordinateur.
- Cibles tactiles d'au moins 44 px ; zones sûres iPhone respectées.
- Pixel art net : mise à l'échelle entière, pas de lissage.
- Audio démarré seulement après un premier toucher (règle iOS).
- Phaser n'anime pas les GIF : convertis les GIF de `assets/pokemon/showdown` (face et back) en spritesheets avec un script reproductible.
- Objectifs PROVISOIRES : chargement initial < 5 Mo hors audio, 30 images/s minimum sur mon iPhone, combat chargé à la demande (mesure le poids de `@pkmn/sim`).
- Ne jamais inventer un asset : placeholder visible et signalé.

### 7.1 Droits

Avant de publier un fichier : note sa source et sa licence. Pour les tilesets et sons, préfère le CC0 déjà présent (Kenney, Analog Studios) après vérification de sa licence.

Les sprites, cris et musiques Pokémon et les ressources extraites d'autres fangames ne sont PAS libres de droits. Fais la liste de ceux que la préversion publierait, explique le risque et attends mon accord avant tout déploiement public. Ne publie pas la bande-son BW2.

## 8. Jalons (dans l'ordre)

Chaque jalon = une branche + une pull request + critères vérifiés.

- **J0.** Audit d'une page + plan chiffré en jours + liste de mes décisions. STOP, attends.
- **J1.** Projet, lint, tests, CI, page vide déployée. Accepté si j'ouvre l'URL sur iPhone.
- **J2.** Preuve technique : un combat Gen 9 tourne dans Safari mobile. Mesure poids et temps de chargement. Si échec : explique et propose des options. STOP.
- **J3.** `BattleSession` complète + tests.
- **J4.** Scène de combat (placeholders acceptés).
- **J5.** Carte, déplacement, PNJ, rencontres.
- **J6.** Capture, XP, soin, sauvegarde.
- **J7.** Assets définitifs, sons, test complet sur iPhone, rapport final.

## 9. Tests exigés (Vitest, graine fixe)

- avantage de type ; brûlure (dégâts résiduels Gen 9 : 1/16 des PV max) ;
- changement volontaire et remplacement forcé après K.O. ; fin de combat ;
- choix illégal refusé ; rejouabilité avec la même graine ;
- capture réussie, ratée, interdite contre un dresseur ;
- objet qui consomme le tour ; XP et niveau ;
- sauvegarde → rechargement → migration ; fichier corrompu → copie de secours ;
- règle de lint : aucun import Phaser dans `src/core`.

Plus un test de bout en bout (Playwright, viewport iPhone) du parcours complet.

## 10. Terminé quand

- Je joue le parcours de la section 4 en entier sur mon iPhone, sans blocage.
- Je ferme Safari, je reviens, « Continuer » reprend au bon endroit.
- `npm run lint`, `test` et `build` passent en CI.
- `CREDITS.md` et `LIMITATIONS.md` sont à jour.

## 11. Règles de travail

- Demande avant : nouvelle bibliothèque, changement de structure de données, modification d'une règle B1-B8, suppression ou déplacement de fichiers existants.
- Détail mineur non précisé : choisis, note le choix, continue.
- N'annonce jamais « ça marche » sans la commande lancée et son résultat.
- Sépare toujours : testé / non testé / supposé.
- Ne réécris pas la documentation ; note l'avancement dans la feuille de route.
- Ne touche pas à l'ancien projet Toryguite.

---

# Points de vigilance techniques à mettre en évidence

> Cette section complète la mission sans modifier ses décisions figées ni élargir son périmètre. Chaque point doit être vérifié et rapporté avant de devenir une décision technique.

## VIGILANCE 1 — Compatibilité et déterminisme de Pokémon Showdown

**Risque :** l'API réelle de `@pkmn/sim`, son système de choix, ses données et la gestion de l'aléatoire peuvent ne pas correspondre exactement à l'interface `BattleSession` souhaitée.

**À vérifier avant J3 :**
- versions exactes et compatibilité mutuelle des paquets `@pkmn/*` ;
- API publique réellement disponible pour créer une bataille, soumettre les choix et lire les demandes ;
- possibilité de contrôler/rejouer la graine dans la version retenue ;
- stabilité de l'ordre des événements et stratégie d'adaptation du protocole vers des événements typés ;
- absence de fuite de chaînes/protocole Showdown vers les scènes et l'interface.

**Preuve attendue :** prototype minimal reproductible, mêmes équipes + même graine + mêmes choix, puis comparaison du résultat et des événements. Si le déterminisme complet n'est pas garanti, le signaler clairement et proposer une solution circonscrite.

## VIGILANCE 2 — Objets du sac et actions de tour

**Risque :** Potion et Poké Ball appartiennent au système d'aventure et ne sont pas nécessairement des commandes natives utilisables comme des attaques ou changements dans un combat Showdown standard.

**À vérifier avant de poursuivre l'intégration :**
- comment représenter une action d'objet sans modifier arbitrairement les règles Gen 9 ;
- comment faire consommer exactement un tour à l'objet ;
- comment empêcher les doubles actions et les objets illégaux ;
- comment distinguer capture sauvage, combat de dresseur et fuite ;
- comment conserver la synchronisation entre le simulateur et le sac du jeu.

**Preuve obligatoire :** un test automatisé démontrant qu'une Potion ou une Poké Ball consomme le tour, que l'adversaire agit dans le même tour et qu'un choix illégal est refusé. Aucun contournement ne doit être déclaré fonctionnel sans ce test.

## VIGILANCE 3 — Safari iOS, poids et performances

**Risque :** le poids initial de Phaser, du simulateur et des données peut dépasser l'objectif mobile ou provoquer des ralentissements/mémoires insuffisantes sur iPhone.

**À mesurer dès J1/J2 :**
- poids transféré initialement, séparément du poids chargé à la demande ;
- poids réel du module de combat `@pkmn/sim` et de ses dépendances dans le bundle de production ;
- temps de démarrage, temps d'ouverture du combat et fréquence d'images sur Safari iOS ;
- comportement en portrait, avec les zones sûres, et après retour au premier plan ;
- fonctionnement avec réseau lent ou interrompu pendant le chargement.

Les seuils « moins de 5 Mo hors audio » et « au moins 30 images/s » restent des objectifs provisoires à mesurer, pas des performances garanties.

## VIGILANCE 4 — Sauvegarde et stockage iOS

**Risque :** le stockage web peut être refusé, effacé ou limité, notamment en navigation privée ou après une décision du navigateur/système.

**À tester :**
- détection d'un stockage indisponible ou en échec ;
- sauvegarde atomique avec copie de secours et récupération après données corrompues ;
- migration de versions ;
- fermeture réelle de Safari puis retour par « Continuer » ;
- export/import manuel comme solution de récupération.

Ne jamais promettre une persistance absolue du stockage local du navigateur. En cas d'indisponibilité, afficher une explication claire et proposer l'export si possible.

## VIGILANCE 5 — Données des starters et localisation française

**Risque :** les trois starters confirmés par le propriétaire peuvent être partiellement absents ou incomplets dans les données de la génération 9 utilisées par Showdown ; les attaques par niveau et les noms français peuvent provenir de sources distinctes.

**À vérifier en J2 :**
- Bulbizarre, Ouisticram et Grenousse dans les données réellement embarquées ;
- statistiques, types, talents et attaques apprises par niveau ;
- différence entre espèce connue, données de combat présentes et learnset complet disponible ;
- provenance exacte et version des données ;
- source et couverture de la table française (espèces, attaques, talents, objets).

Ne pas remplacer un starter confirmé ni inventer des attaques pour masquer une lacune. Documenter les absences et proposer une décision si elles empêchent le combat.

## VIGILANCE 6 — Droits et exposition publique des assets

**Risque :** la présence d'un fichier dans le dépôt ou dans une bibliothèque ne prouve pas qu'il est autorisé à être redistribué publiquement dans la préversion.

**Avant tout déploiement public contenant des ressources :**
- produire une liste exhaustive des fichiers réellement servis par l'application ;
- indiquer pour chacun la source, l'auteur si connu, la licence ou l'autorisation documentée ;
- distinguer CC0 vérifié, autorisation explicite, licence incertaine et contenu Pokémon protégé ;
- exclure par défaut sprites, cris, musiques Pokémon et ressources extraites d'autres fangames tant que le propriétaire n'a pas donné son accord explicite à leur publication ;
- ne jamais inclure la bande-son BW2.

**Blocage :** aucun déploiement public avec un asset dont les droits n'ont pas été vérifiés et soumis au propriétaire. Une page vide ou une version avec placeholders clairement identifiés peut être évaluée séparément.

## VIGILANCE 7 — Prévisualisation accessible depuis l'iPhone

**Risque :** une CI verte ne prouve pas que la page est utilisable dans Safari sur le téléphone du propriétaire.

**À vérifier à chaque jalon jouable :**
- URL HTTPS accessible sans compte ni installation ;
- déploiement rattaché à la branche/PR attendue ;
- test manuel réel sur iPhone avant acceptation ;
- erreurs de chargement, affichage, commandes tactiles et reprise après interruption ;
- possibilité de revenir à une version de prévisualisation antérieure en cas de régression.

La validation du propriétaire sur son téléphone reste un critère d'acceptation, pas une étape que l'automatisation peut simuler.

## VIGILANCE 8 — Cohérence documentaire et respect du périmètre

- Les documents B1 à B8 restent la référence des règles Gen 9, sauf décision propriétaire datée plus récente.
- La mission ne doit pas réintroduire les combats doubles, le 3v3, les Méga, le Dynamax, la Téracristallisation, le multijoueur ou les autres systèmes explicitement hors périmètre.
- Tout désaccord entre les documents ciblés doit être signalé avec chemins, sections et dates ; ne pas arbitrer silencieusement.
- Les contenus narratifs non confirmés doivent être explicitement étiquetés « PROVISOIRE ».
- Aucune ressource inutilisée ne doit être copiée dans `public/assets` : seuls les fichiers réellement consommés par la tranche sont publiés.
- Toute nouvelle bibliothèque, modification d'une structure de données, d'une règle B1-B8, suppression ou déplacement de fichiers nécessite l'accord préalable du propriétaire.

---

## Conditions de démarrage et état de validation

- **Maintenant :** mission conservée dans GitHub comme référence de périmètre.
- **Non commencé :** J0 audit, clone partiel, branche de travail, PR, code, CI, tests, assets de préversion et déploiement.
- **Prochaine étape uniquement après instruction du propriétaire :** J0, puis arrêt obligatoire à la remise du plan et des décisions à prendre.
- **Règle d'annonce :** toute affirmation « testé » doit préciser la commande ou le test exécuté et son résultat ; séparer systématiquement testé, non testé et supposé.

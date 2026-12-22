# B5 — Trace des calculs tactiques Run & Bun 1.07

**Responsable :** P2 / IA2  
**Date :** 21 décembre 2026  
**Statut :** décomposition documentaire des calculs publiés ; non arbitrée par P1 ; non implémentée et non exécutée.  
**Source primaire de règles :** Croven, *Pokémon Run and Bun (1.07) AI document*, https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07 (le guide précise lui-même qu'il n'est pas exhaustif et peut comporter des erreurs/omissions).  
**Source de recoupement consultée :** copie secondaire intitulée *Run and Bun AI Strategy Guide*, https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07. Cette copie présente des écarts rédactionnels et des précisions qui sont signalés au §10 ; elle n'est pas assimilée à une seconde preuve indépendante du runtime.  
**Documents Sunset Arise liés :** `B5_RUN_AND_BUN_COMPARATIVE_CALIBRATION.md`, `B5_AI_TACTICAL_DECISION_MATRIX.md`, `B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md`, `B5_AI_INFORMATION_ACCESS_MATRIX.md`.

## 1. Résultat principal : le score offensif est additif

Le guide ne décrit pas simplement trois scores finaux indépendants. Pour les attaques ordinaires, il décrit une séquence de calcul en couches :

1. calculer un jet de dégâts aléatoire pour chaque attaque candidate ;
2. identifier l'attaque au plus haut dégât calculé ;
3. attribuer à cette attaque le bonus « meilleure attaque » (+6 avec environ 80 % de probabilité, +8 avec environ 20 %) ;
4. déterminer séparément si l'attaque met K.-O. la cible ;
5. si K.-O., ajouter le bonus de K.-O. : +6 si l'IA agit avant la cible, ou si l'attaque a priorité alors que l'IA est plus lente ; +3 si l'IA est plus lente sans cette exception ;
6. ajouter, le cas échéant, les bonus conditionnels documentés par talent ou effet spécial.

Ainsi, sous les conditions génériques du guide :

| Situation | Décomposition rapportée | Total résultant |
|---|---|---:|
| Meilleur dégât sans K.-O. | +6 ou +8 | +6 / +8 |
| K.-O. lent | (+6 ou +8) + 3 | +9 / +11 |
| K.-O. rapide | (+6 ou +8) + 6 | +12 / +14 |
| K.-O. avec Moxie, Beast Boost, Chilling Neigh ou Grim Neigh | total précédent +1 si condition applicable | +10/+12 ou +13/+15 selon le cas |

**Précautions :**
- Les +9/+11 et +12/+14 sont les totaux issus de couches additives, pas un bonus de K.-O. à additionner une seconde fois.
- Le guide dit que si plusieurs attaques mettent K.-O., elles peuvent toutes être considérées comme les meilleures attaques pour ce traitement.
- Le guide traite une égalité de vitesse comme favorable à l'IA pour la classification « rapide ».
- Le bonus de critique élevée + super efficace est décrit comme un +1 avec 50 % de probabilité dans la branche concernée ; il ne doit pas être généralisé à toutes les attaques super efficaces.
- Les attaques à dégâts spéciaux exclues du jet de dégâts standard ont des exceptions documentées au §3.

## 2. Ordre de calcul et données nécessaires

| Phase | Données nécessaires selon le guide | Sortie à tracer |
|---|---|---|
| Filtre d'utilité | cible, état, effets déjà actifs, immunités et restrictions propres à l'action | action exclue ou admissible |
| Simulation offensive | dégâts calculés pour chaque attaque, jet retenu, cible, ordre/vitesse, priorité | dégâts estimés et attaque(s) maximales |
| Détection K.-O. | PV cible, dégâts calculés et séquence d'action | K.-O. possible ou non |
| Bonus générique | statut meilleure attaque, K.-O., vitesse/priorité | composantes +6/+8 et +3/+6 |
| Bonus spécialisé | move, talent, objet, cible, partenaire et format | composantes additionnelles ou pénalités |
| Sélection | scores finaux des actions/cibles admissibles | maximum ; tirage aléatoire parmi égalités |

Le guide précise qu'en double, chaque couple « attaque + cible possible » est évalué. La sélection porte donc sur des couples action-cible, et non sur un choix de move suivi d'une cible arbitraire.

Le guide dit que les égalités de score d'action sont départagées aléatoirement. Il ne documente pas ici le détail de l'implémentation RNG, la graine ou l'indépendance statistique des différents tirages.

## 3. Exceptions au calcul des dégâts ordinaires

Le guide indique que les attaques suivantes ne suivent pas le jet standard de dégâts et ne reçoivent donc pas automatiquement le bonus « meilleure attaque » +6/+8 :
- Explosion, Final Gambit et Rollout ;
- Relic Song, Meteor Beam ;
- attaques de piégeage infligeant des dégâts (ex. Whirlpool) ;
- Future Sight.

Le guide précise que, sauf Explosion, Final Gambit et Rollout, ces attaques conservent généralement une vérification de K.-O. et peuvent recevoir les bonus de K.-O. génériques, en plus de leur IA spéciale additive lorsqu'elle est décrite. Cette distinction évite de confondre « exclu du meilleur jet de dégâts » et « incapable de recevoir un bonus de K.-O. ».

Exemples de branches spéciales documentées :
- **Future Sight :** +8 si l'IA est plus rapide et sera mise K.-O. par la cible ; sinon +6 ; le bonus K.-O. générique peut s'ajouter.
- **Relic Song :** +10 en forme de base de Meloetta ; inutilisée (-20) en forme Pirouette ; les bonus génériques K.-O. peuvent s'ajouter.
- **Rollout :** score fixe +7 selon le guide.
- **Pursuit :** bonus spécial selon capacité de K.-O. et PV de la cible ; si l'IA est plus rapide, un +3 additionnel est décrit. Le guide donne explicitement un exemple de cumul avec le bonus de K.-O. générique.
- **Fell Stinger :** score total spécial lorsque la capacité met K.-O. et que l'Attaque n'est pas au maximum ; le total dépend de la vitesse et de la branche probabiliste.
- **Attaques prioritaires :** lorsque l'IA est plus lente et serait mise K.-O. par le Pokémon joueur, les attaques offensives prioritaires reçoivent un +11 additionnel dans la branche décrite. Ce bonus est distinct du bonus K.-O. générique.

Ces exemples ne sont applicables à Sunset Arise que si le move, sa mécanique, la forme, le talent et les conditions existent réellement dans le contenu et les règles retenus.

## 4. Modificateurs probabilistes : ne pas aplatir en moyenne

Le guide documente plusieurs branches probabilistes, par exemple :
- meilleure attaque : +6 environ 80 % / +8 environ 20 % ;
- Will-O-Wisp : dans environ 37 % des évaluations, vérifier certaines conditions et ajouter jusqu'à +1 par condition ; dans les autres évaluations, conserver la base +6 ;
- sommeil non offensif : dans 25 % des évaluations, vérifier l'éligibilité au sommeil et des synergies, avec jusqu'à +3 ; dans les autres, rester à +6 ;
- Thunder Wave et équivalents : score conditionnel +8 ou +7, puis pénalité additionnelle -1 dans 50 % des cas ;
- soins : certaines branches du sous-algorithme « Should AI Recover » sont probabilistes (50 % ou 75 % selon état/vitesse).

**Règle de lecture :** une probabilité associée à une branche ne signifie pas nécessairement que le score doit être remplacé par son espérance mathématique. Le guide décrit une sélection avec des scores tirés/ajustés par évaluation. Il ne précise pas si tous les tirages sont indépendants, corrélés ou réutilisés entre candidats. Toute implémentation fidèle devrait documenter l'ordre des tirages, leur portée et le comportement en cas de réévaluation ; ces détails ne peuvent pas être inventés à partir du seul guide.

Pour Sunset Arise, les tirages d'évaluation doivent rester séparés du RNG de résolution du combat et relever de l'autorité RNG convenue. Une seed de test contrôlée peut rendre une fixture reproductible, mais ne doit jamais être exposée à l'observation de l'IA.

## 5. Sous-algorithme « Should AI Recover » — arbre rapporté

Le guide distingue la décision « faut-il récupérer ? » du score de l'action de soin. Les taux de récupération utilisés dans les projections sont :
- soin standard : 50 % des PV max ;
- soin météo : environ 67 % ;
- Rest : 100 %.

Le pseudo-flux documentaire rapporté est le suivant :

1. Si l'IA est sous poison toxique : retourner **False**.
2. Si les dégâts infligés par le Pokémon joueur sont égaux ou supérieurs au montant de soin projeté : retourner **False**.
3. Si l'IA est plus rapide :
   - si le joueur peut mettre K.-O. l'IA avant le soin, mais ne le peut plus après le soin : **True** ;
   - si le joueur ne peut pas mettre K.-O. l'IA : entre plus de 40 % et moins de 66 % PV, **True 50 % / False 50 %** ; sous 40 % PV, **True** ;
4. Si l'IA est plus lente :
   - sous 70 % PV : **True 75 % / False 25 %** ;
   - sous 50 % PV : **True** ;
5. si aucune branche ne s'applique : **False**.

Le guide indique ensuite, pour le score des soins standard : +7 si la fonction renvoie True, +5 sinon ; pas de soin à PV max (score -20) et pénalité -6 à partir de 85 % PV. Rest a des branches de score supplémentaires (+8 si récupération utile et condition de soutien/sommeil satisfaite, +7 si utile sans cette condition, +5 sinon). Les soins sous soleil peuvent recalculer avec un rendement de 50 % si les conditions de la branche météo ne sont pas réunies.

**Ambiguïtés à conserver visibles :**
- Le texte emploie des seuils « below » / « below 66% » / « below 40% » / « below 70% » / « below 50% » ; les égalités exactes aux bornes ne sont pas entièrement précisées.
- Le guide ne spécifie pas ici les règles d'arrondi des PV restaurés ni les interactions exhaustives avec chaque effet Gen 9.
- La formulation des branches ne suffit pas à déduire tous les détails d'ordre de contrôle ; les frontières exactes doivent être confirmées sur une source d'implémentation avant de prétendre à une reproduction exacte.

## 6. Implications de calibration pour les deux profils

| Dimension | Profil inspiré (moins difficile) | Profil fidèle documenté |
|---|---|---|
| Architecture | peut reprendre le pipeline filtre → évaluation → score → sélection, avec moins de branches | reproduire les couches documentées applicables, sans prétendre connaître le code runtime |
| Offensif | simplification et valeurs à arbitrer par P1 ; pas de valeurs proposées ici | couches meilleure attaque + K.-O. + exceptions move/talent, avec leurs conditions publiées |
| Non offensif | sous-ensemble cohérent de familles et paramètres à arbitrer | règles move par move documentées et applicables |
| Aléatoire | politique et fréquence de variation à arbitrer ; reproductibilité exigée | branches probabilistes publiées ; détails RNG non documentés restent une limite |
| Doubles | coordination simplifiée à définir | chaque couple attaque-cible et les effets de partenaire documentés, si présents |
| Connaissance | frontière Sunset Arise conservatrice | même frontière conservatrice ; la connaissance omnisciente de Run & Bun n'est pas transférée sans décision P1-11-A/B |

Les deux profils restent des **profils de décision**, jamais des modifications de dégâts, précision, priorité, PP ou règles de combat.

## 7. Décisions et validations qui restent ouvertes

P1 doit encore arbitrer le sens du profil inspiré, le périmètre de fidélité, les barèmes, les branches move par move, les probabilités, le Post-KO, les switches et le départage. Les décisions P1-11-A/B continuent de gouverner les informations autorisées.

Pour établir une fidélité supérieure au niveau documentaire, il faudrait au minimum :
1. confirmer la version exacte et la provenance de chaque règle ;
2. disposer d'une source primaire exploitable pour les zones ambiguës (notamment Post-KO et ordre RNG) ;
3. vérifier l'existence et la compatibilité des moves, talents, objets et formes dans Sunset Arise Gen 9 ;
4. construire des fixtures numériques après arbitrage P1 ;
5. exécuter les fixtures contre l'implémentation et conserver les traces de calcul.

**Statut :** décomposition documentaire ajoutée ; aucun coefficient Sunset Arise n'est approuvé ; aucun test, benchmark, POC ou test runtime n'a été effectué.

### 3.1 Traitement propre aux attaques de piégeage

Les attaques de piégeage infligeant des dégâts sont exclues du jet standard « meilleure attaque », mais le guide leur attribue néanmoins un score propre : +6 environ 80 % / +8 environ 20 %. Il ne faut donc pas les traiter comme des actions sans score offensif, ni leur attribuer deux fois le bonus +6/+8. Leurs éventuels bonus de K.-O. doivent être tracés séparément conformément à la règle générale des exceptions décrite ci-dessus.


## 8. Catalogue détaillé des attaques et branches spéciales

Les valeurs ci-dessous sont celles rapportées par le guide 1.07. La mention « score spécial » ne signifie pas toujours « total final » : le guide indique explicitement quelles branches s'ajoutent au score générique et lesquelles donnent un total déjà calculé. Les distinctions suivantes évitent les doubles additions.

### 8.1 Pursuit

| Condition documentée | Score spécial Pursuit |
|---|---:|
| Pursuit peut mettre K.-O. la cible | +10 |
| Ne met pas K.-O. et cible sous 20 % PV | +10 |
| Ne met pas K.-O. et cible sous 40 % PV | +8 avec 50 % de probabilité, sinon aucun bonus |
| IA plus rapide, quelle que soit la branche ci-dessus | +3 additionnel |

Le guide précise que ces bonus se cumulent avec les bonus génériques de K.-O. Exemple explicitement donné : Pursuit qui met K.-O. une cible alors que l'IA est plus lente = +10 (Pursuit) +3 (bonus K.-O. lent) +6/+8 (meilleure attaque si elle est retenue comme telle) ; le guide donne comme exemple le cumul Pursuit + bonus K.-O., mais la question de l'éligibilité « meilleure attaque » doit être traitée selon la règle exacte de la version de source. Ne pas présumer une couche si le move n'entre pas dans la sélection du jet standard.

### 8.2 Sucker Punch

Si l'IA a utilisé Sucker Punch au tour précédent, le score reçoit -20 avec 50 % de probabilité, sinon aucun changement. Le fait que le Sucker Punch précédent ait échoué ou réussi ne change pas cette règle décrite.

La condition est l'historique d'utilisation, pas une prédiction de l'action du joueur au tour précédent. Le test doit donc distinguer « utilisé et échoué », « utilisé et réussi » et « non utilisé », sans inventer de branche de réussite.

### 8.3 Fell Stinger

Si l'Attaque de l'IA n'est pas au maximum et que Fell Stinger met K.-O. :
- IA plus rapide : **score total** +21 (80 %) ou +23 (20 %) ;
- IA plus lente : **score total** +15 (80 %) ou +17 (20 %).

Le guide présente ces valeurs comme un total, contrairement aux bonus additifs de Pursuit/Future Sight/Relic Song. Ne pas ajouter une seconde fois le +6/+8 de meilleure attaque ou le bonus générique de K.-O. sans preuve que l'implémentation les cumule malgré la formulation « Total score ». Si la condition de K.-O. ou le plafond d'Attaque n'est pas satisfait, le move est traité comme une attaque ordinaire.

### 8.4 Future Sight

Score spécial de base :
- +8 si l'IA est plus rapide que la cible et est elle-même mise K.-O. par la cible ;
- +6 dans les autres cas.

Le guide indique explicitement que ce score spécial s'ajoute aux bonus génériques de K.-O. Il faut donc enregistrer séparément le score spécial, le test de K.-O. différé et les éventuels bonus génériques. Le texte ne détaille pas entièrement la simulation temporelle du coup différé ni les effets de changement de cible ; ceux-ci ne doivent pas être inventés.

### 8.5 Relic Song

- Meloetta en forme de base : bonus spécial +10 ;
- Meloetta en forme Pirouette : score -20 / ne choisit pas Relic Song.

Le +10 se cumule avec les bonus génériques de K.-O. Le guide donne l'exemple d'un K.-O. lent : +10 +3 = +13, avant tout autre modificateur applicable. La forme est une précondition explicite ; ne pas extrapoler cette règle à d'autres espèces ou formes.

### 8.6 Rollout et attaques à traitement de dégâts spécial

Rollout reçoit toujours +7 selon le guide. Il est explicitement exclu du jet standard « meilleure attaque » et des vérifications génériques de K.-O. mentionnées pour les autres exceptions. Ne pas lui ajouter automatiquement +6/+8 ou un bonus de K.-O.

Explosion et Final Gambit sont également exclus du jet standard et de la liste des exceptions qui conservent le contrôle générique de K.-O. Le document de référence ne fournit pas, dans les extraits vérifiés, un barème spécial complet pour ces deux moves : leur score doit donc rester « non spécifié dans la source consultée » plutôt que d'être déduit de Rollout.

### 8.7 Counter et Mirror Coat

Score de base +6. Branches conditionnelles rapportées :
- si la cible peut mettre l'IA K.-O., mais que l'IA possède Sturdy ou Focus Sash actif à 100 % PV, et que la cible ne possède que des attaques du type correspondant à Counter/Mirror Coat : +2 ;
- si la cible ne peut pas mettre l'IA K.-O. et ne possède que des attaques du type correspondant : +2 avec environ 80 % de probabilité, aucun bonus dans les autres cas ;
- indépendamment : si l'IA est plus rapide, -1 avec 25 % de probabilité ;
- indépendamment : si le joueur possède des attaques de statut, -1 avec 25 % de probabilité ;
- si la cible peut mettre l'IA K.-O. sans Sturdy/Sash actif, le guide indique une pénalité -20 dans la description étendue de la branche Counter/Mirror Coat.

Les conditions « uniquement physique » / « uniquement spécial » sont déterminantes. Un set mixte ne doit pas être assimilé à un set pur. Les branches probabilistes peuvent se cumuler selon le texte, mais leur ordre et l'indépendance des tirages ne sont pas spécifiés.

### 8.8 Shell Smash

Score de base +6, puis ajustements rapportés :
- cible incapacitated (gel sans move de dégel, sommeil ou recharge) : +3 ;
- si la cible ne peut pas mettre l'IA K.-O. après Shell Smash : +2 ;
- si elle peut mettre l'IA K.-O. après Shell Smash : -2 ;
- si l'Attaque de l'IA est déjà au moins à +1, ou si l'une de ses statistiques offensives est à +6 : move inutilisé, -20.

Le guide précise que l'IA tient compte des baisses de défense et de White Herb si elle est plus rapide. La simulation doit donc comparer l'état après application des changements de stats, et non seulement l'état initial. Le traitement exact des égalités et de l'ordre d'application des effets doit être validé avec le moteur Gen 9.

### 8.9 Belly Drum

- cible incapacitated (gel, sommeil ou recharge) : +9 ;
- sinon, si la cible ne peut pas mettre l'IA K.-O. après Belly Drum : +8 ;
- sinon : +4.

Le guide indique que l'IA prend en compte une Sitrus Berry détenue par elle. Le calcul de survie doit donc intégrer le soin de l'objet si ses conditions d'activation sont remplies. Le guide ne précise pas dans cet extrait toutes les interactions d'objets/anti-soin ; ne pas les extrapoler.

### 8.10 Coaching (doubles)

Score de base +6. En double, si le partenaire n'a pas Contrary :
- si son Attaque est sous +2, ajouter 1 moins le stage d'Attaque actuel ;
- si sa Défense est sous +2, ajouter 1 moins le stage de Défense actuel ;
- ajouter ensuite +1 environ 80 % du temps, selon la description détaillée du guide.

Hors double ou si le partenaire a Contrary, le guide indique que Coaching n'est pas utilisé (score -20). Cette branche illustre que le choix dépend de l'état du partenaire et que l'évaluation d'un move ne peut pas être réduite à l'état du Pokémon actif.

### 8.11 Limites et règles d'implémentation de la trace

Pour chaque move spécial, une fixture future doit porter :
- la condition d'entrée exacte et l'état qui la rend vraie/fausse ;
- le score spécial séparé du score générique ;
- l'indication explicite « bonus additif » ou « total spécial » ;
- le ou les tests K.-O. et l'instant de résolution considéré ;
- les conditions d'espèce, de forme, d'objet, de talent et de format ;
- chaque branche probabiliste, son résultat et sa provenance RNG ;
- la liste des interactions non documentées qui restent en statut inconnu.

Aucune valeur de ce catalogue n'est adoptée pour Sunset Arise avant décision P1. Les mécaniques absentes du roster ou incompatibles avec Gen 9 doivent être marquées non applicables. Les erreurs connues du guide ou du jeu d'origine ne doivent pas être reproduites automatiquement.



## 9. Actions non offensives — décomposition des branches documentées

Cette section complète les attaques spéciales du §8. Les valeurs sont rapportées par le guide communautaire Run & Bun 1.07 ; elles ne sont ni des paramètres Sunset Arise ni une preuve du code runtime. Le guide étant déclaré non exhaustif, les branches absentes restent inconnues.

### 9.1 Pose de hazards : valeur marginale et probabilités

| Action | Premier tour de pose | Tours ultérieurs | Ajustement documenté |
|---|---:|---:|---|
| Stealth Rock | +8 (25 %) / +9 (75 %) | +6 (25 %) / +7 (75 %) | réduction de 1 si au moins une couche pertinente est déjà présente |
| Spikes | +8 (25 %) / +9 (75 %) | +6 (25 %) / +7 (75 %) | réduction de 1 si au moins une couche pertinente est déjà présente |
| Toxic Spikes | +8 (25 %) / +9 (75 %) | +6 (25 %) / +7 (75 %) | réduction de 1 si au moins une couche pertinente est déjà présente |
| Sticky Web | +9 (25 %) / +12 (75 %) | +6 (25 %) / +9 (75 %) | barème distinct ; ne pas lui appliquer le barème des trois autres hazards |

La source ne doit pas être interprétée comme un simple « score par couche » : les valeurs dépendent du premier tour de pose et des couches déjà présentes. La pertinence tactique des cibles de réserve, les immunités, les absorptions/nettoyages et la possibilité réelle de poser l'effet doivent être évaluées séparément par le moteur et par le filtre d'utilité. Les règles exactes de réduction par chaque nombre de couches doivent être confirmées avant toute reproduction plus fine.

### 9.2 Protect et King's Shield

Le score de base rapporté est +6. Le guide décrit des pénalités dépendant notamment de l'historique de protection, de l'état du Pokémon et de la situation tactique ; la répétition peut recevoir -20 avec 50 % de probabilité dans la branche décrite. King's Shield possède des conditions propres à son effet et ne doit pas être supposé identique à Protect pour toutes les interactions.

Pour une trace exploitable, conserver séparément : capacité utilisée, tour/présence, historique de protection, effet réellement activable, menaces qui seraient bloquées, état/statut de l'adversaire, branche probabiliste et score de base/modificateur. Le détail complet des cas de statut et de première utilisation n'est pas entièrement spécifié dans le résumé de source disponible : ne pas compléter par intuition.

### 9.3 Contrôle de vitesse : Tailwind et Trick Room

- **Tailwind :** +9 si l'IA ou son partenaire est plus lent qu'au moins un Pokémon joueur présent ; sinon +5.
- **Trick Room :** +10 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur présent ; sinon +5 ; -20 si Trick Room est déjà actif.

Ces règles exigent un instantané des combattants actifs, des vitesses effectives et du terrain. Elles ne justifient pas de comparer les vitesses de base seulement. Les durées restantes, la priorité, les effets qui inversent/modifient l'ordre et la compatibilité avec les règles Gen 9 doivent être traités par le moteur. Le guide ne donne pas dans ces extraits une formule générale pour chaque interaction de durée/ordre ; celles-ci restent à vérifier.

### 9.4 Toxic, Thunder Wave, Will-O-Wisp et sommeil

| Action | Base / score rapporté | Branche additionnelle ou condition |
|---|---:|---|
| Toxic | +6 | Dans environ 38 % des évaluations sans K.-O., si cible empoisonnable et au-dessus de 20 % PV : bonus conditionnel ; +1 si elle n'a aucune attaque offensive ; +2 si l'IA possède Hex, Venom Drench ou Merciless, sinon +1. Environ 62 % : pas de bonus correspondant. |
| Thunder Wave | +8 si la paralysie change le rapport de vitesse ou active une synergie ; sinon +7 | Pénalité -1 avec 50 % de probabilité dans la branche décrite. |
| Will-O-Wisp | +6 | Environ 37 % des évaluations testent les conditions liées aux attaques physiques adverses et/ou à Hex, avec jusqu'à +1 par condition ; le reste reste à +6. Pénalité -1 séparée avec 50 % de probabilité selon le guide. |
| Sommeil non offensif | +6 | Dans 25 % des évaluations, conditions d'éligibilité/synergie pouvant ajouter jusqu'à +3 ; sinon +6. |

Pour chaque statut, distinguer l'immunité/éligibilité de la cible, le statut déjà présent, les effets de terrain/talent, la valeur tactique attendue et la branche RNG. Ne pas additionner une condition de synergie si l'effet principal ne peut pas s'appliquer. Le guide ne permet pas de reconstruire toutes les conditions d'immunité et de durée ; les règles Gen 9 applicables doivent provenir du moteur Sunset Arise.

### 9.5 Taunt, boosts et autres actions de soutien

- **Taunt :** +9 dans certains cas documentés, notamment empêcher Trick Room, Aurora Veil ou Defog ; +5 sinon.
- **Agility / Rock Polish / Autotomize :** +7 si l'IA est plus lente ; -20 sinon.
- **Coaching :** voir §8.10 ; évaluation liée au partenaire et à ses stages.
- **Helping Hand / Follow Me :** score de base +6 selon la comparaison ; restrictions liées au couple d'actions et au partenaire.
- **Stealth Rock/Spikes/Toxic Spikes/Sticky Web :** ne pas les ramener au score de base générique, leurs branches sont définies au §9.1.

Les exemples Taunt ne constituent pas une liste exhaustive de toutes les cibles valables. Les boosts doivent prendre en compte l'état après modification et la menace adverse, pas uniquement le stage initial.

### 9.6 Récupération : séparer le prédicat et le score

Le sous-algorithme « Should AI Recover » et les taux de récupération sont décrits au §5. Pour les fixtures, conserver deux décisions séparées :
1. le prédicat d'utilité/survie du soin (PV actuels/max, soin projeté, dégâts entrants, statut, météo, vitesse et possibilité d'être mis K.-O. avant/après soin) ;
2. le score de l'action Recover/Rest qui consomme ce prédicat.

Repères rapportés : soin standard +7 si le prédicat est vrai, +5 sinon ; -20 à PV max et -6 à partir de 85 % PV. Rest : +8 si le soin est utile et la condition de soutien/sommeil est satisfaite, +7 si utile sans cette condition, +5 sinon. Les soins météo ont un rendement de projection rapporté d'environ 67 %, avec une branche soleil pouvant recalculer à 50 % si ses conditions ne sont pas réunies.

Les seuils stricts « sous 66 % », « sous 40 % », « sous 70 % » et « sous 50 % » du §5 ne fixent pas la valeur exacte aux frontières. Ne pas choisir arbitrairement le comportement à 40/50/66/70 %.

### 9.7 Couches de score et limites de reproduction

Pour chaque action non offensive, la trace future doit distinguer :
- admissibilité et effet déjà présent ;
- score de base propre à l'action ;
- bonus conditionnels, avec préconditions ;
- pénalités et leur portée ;
- branche probabiliste, résultat et trace RNG ;
- état du terrain/partenaire/cibles utilisé ;
- score final et raison de sélection.

Les probabilités du guide ne doivent pas être transformées automatiquement en espérance mathématique. Leur ordre, leur indépendance et leur portée entre réévaluations ne sont pas tous connus. Les deux profils Sunset Arise doivent conserver les mêmes règles moteur, la même frontière d'information autorisée et une séparation stricte entre décision IA et RNG de résolution du combat.

**Statut :** décomposition documentaire uniquement ; aucune règle non offensive n'est approuvée pour Sunset Arise ; aucun test, benchmark, POC ou runtime n'a été exécuté.


## 10. Recoupement des deux copies du guide — divergences et niveau de confiance

Deux copies du document attribué à Croven ont été consultées :
- copie de référence : [AI Document for RnB 1.07](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07) ;
- copie de recoupement : [Run and Bun AI Strategy Guide](https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07).

Il s'agit de deux publications du même guide attribué au même auteur, et non de deux implémentations indépendantes. Leur accord augmente la confiance dans la transcription des règles, mais ne prouve pas le comportement du code exécuté.

### 10.1 Switch volontaire : précision importante de la copie secondaire

La copie secondaire précise que le switch volontaire décrit concerne les combats simples. En double, l'IA ne switcherait pas, sauf situations de niche telles que Perish Song.

Conditions rapportées pour le switch simple :
1. toutes les actions disponibles de l'IA sont considérées inefficaces (score inférieur ou égal à -5) ;
2. au moins un Pokémon de réserve passe le filtre de viabilité : plus rapide que le Pokémon joueur sans être mis K.-O. en un coup, ou plus lent sans être mis K.-O. en deux coups ;
3. le Pokémon actif de l'IA n'est pas déjà sous 50 % PV ;
4. si les conditions sont réunies, une décision probabiliste de switch à 50 % est rapportée ;
5. le choix de la réserve utilise le classement Post-KO, mais exclut les réserves qui échouent au filtre de viabilité.

**Alerte de bug explicitement signalée par la copie secondaire :** le deuxième filtre serait mal codé dans le jeu d'origine : après avoir trouvé une réserve plus rapide, le code pourrait traiter à tort toutes les réserves suivantes comme plus rapides. Ce bug est une observation rapportée par le guide, pas une règle stratégique à reproduire. La spécification Sunset Arise doit appliquer le filtre indépendamment à chaque candidat.

### 10.2 Classement Post-KO : règle distincte du switch volontaire

La source secondaire décrit un classement de Pokémon à envoyer après un K.-O. :
- +5 : plus rapide et met K.-O. le Pokémon adverse ;
- +4 : plus lent, met K.-O. l'adversaire et ne se fait pas mettre K.-O. ;
- +3 : plus rapide et inflige davantage de dégâts en pourcentage qu'il n'en reçoit ;
- +2 : plus lent et inflige davantage de dégâts en pourcentage qu'il n'en reçoit ;
- +1 : plus rapide ;
- 0 : valeur par défaut ;
- -1 : plus lent et se fait mettre K.-O. en un coup.

Cas particuliers rapportés : Ditto +2 ; Wynaut/Wobbuffet +2 s'ils ne sont ni plus lents ni mis K.-O. en un coup. En cas d'égalité, l'ordre de l'équipe départage.

Ce classement ne doit pas être confondu avec le filtre de switch volontaire : le premier classe les entrées après K.-O. ; le second vérifie si un switch volontaire est autorisé/pertinent avant de sélectionner une réserve. La source Post-KO disponible est une transcription secondaire distincte ; sa fidélité à la feuille de calcul d'origine n'a pas été vérifiée.

### 10.3 Divergence de transcription sur les moves de poison

La copie de référence décrit Toxic avec un bonus conditionnel lié notamment à Hex, Venom Drench ou Merciless. La copie secondaire présente une formulation différente pour les moves de poison et signale que certaines vérifications attendues ne se produisent pas à cause d'un bug, et qu'elles ont été retirées du guide.

Conséquence : le détail du scoring des attaques de poison doit être considéré comme **confiance limitée / transcription divergente**. Ne pas fusionner les deux formulations ni inventer une version « corrigée ». Conserver les deux observations comme éléments de provenance et demander une preuve primaire (code ou reproduction contrôlée) avant de qualifier cette branche de fidèle.

### 10.4 Tableau de confiance documentaire

| Sujet | État de preuve | Traitement P2 |
|---|---|---|
| Pipeline offensif + meilleure attaque + bonus K.-O. | Accord des deux copies | Référence documentaire, runtime non prouvé |
| Switch volontaire simple | Copie secondaire apporte précision et bug signalé | Conditions transcrites ; bug explicitement exclu de toute reproduction |
| Switch volontaire en double | Copie secondaire : généralement absent, exceptions de niche | Ne pas généraliser au double ; cas particuliers à documenter séparément |
| Classement Post-KO | Copie secondaire + fichier texte tiers | Source indirecte ; preuve primaire manquante |
| Moves de poison | Formulations différentes / bug signalé | Confiance limitée ; aucune fusion automatique |
| Ordre exact des tirages RNG | Non établi par les copies | Inconnu ; exiger code ou expérimentation |
| Exhaustivité des scores par move | Guide explicitement non exhaustif | Les absences de règle restent inconnues, pas équivalentes à zéro |

### 10.5 Conséquence pour les deux profils Sunset Arise

- Le profil **inspiré** peut retenir une architecture de filtre de switch et de classement de réserve séparés, mais leurs seuils et leur fréquence restent des décisions P1.
- Le profil **fidèle documenté** ne peut reprendre les conditions que dans la limite des éléments publiés, en marquant les règles issues de copies secondaires et les branches divergentes.
- Aucun profil ne doit reproduire le bug de sélection de réserve signalé.
- Le comportement en double ne doit pas être extrapolé à partir du simple ; les exceptions doivent être confirmées par le périmètre des combats Sunset Arise.
- Les deux profils restent soumis à la frontière d'information approuvée par P1-11-A/B.

**Statut du §10 :** recoupement documentaire ajouté ; aucune règle ni aucun score n'est approuvé pour Sunset Arise ; aucune vérification du code runtime Run & Bun n'a été effectuée.


## 11. Compléments move par move retrouvés dans le guide primaire

L'ouverture directe du document Scribd attribué à Croven a permis de relever des branches qui n'étaient pas encore retranscrites dans les sections précédentes. Les lignes correspondantes sont visibles dans la version consultée du guide (notamment dégâts prioritaires, réduction de stats, moves de soutien, terrain et doubles). Cette section complète la couverture ; elle ne transforme pas ces valeurs en paramètres approuvés de Sunset Arise.

### 11.1 Attaques prioritaires lorsque l'IA est menacée

Si le Pokémon IA est plus lent et peut être mis K.-O. par le Pokémon joueur, toutes les attaques offensives à priorité reçoivent un bonus additionnel de +11 selon le guide.

À tracer séparément :
- menace de K.-O. avant l'action ;
- priorité effective du move candidat ;
- vitesse comparée ;
- bonus +11 ;
- éventuel bonus de K.-O. propre au move si l'attaque candidate met elle-même la cible K.-O.

Le guide ne détaille pas dans ce passage l'ordre de calcul de tous les modificateurs de priorité propres à chaque move ; ne pas extrapoler au-delà de la branche décrite.

### 11.2 Réduction de Vitesse par dégâts

Pour Icy Wind, Electroweb, Rock Tomb, Mud Shot et Low Sweep :
- si le move est le meilleur dégât, il reçoit le bonus standard de meilleure attaque (+6/+8) et les bonus spécifiques de réduction de vitesse décrits ci-dessous ne s'appliquent pas ;
- sinon, si la cible n'a ni Contrary, ni Clear Body, ni White Smoke et que l'IA est plus lente : +6 ;
- dans les autres cas : +5 ;
- en double, Icy Wind et Electroweb reçoivent un +1 additionnel.

Le guide distingue donc le rôle « meilleur dégât » de la valeur tactique de la baisse de vitesse. Une fixture doit couvrir les talents qui empêchent/inversent la baisse, la vitesse avant/après et le format simple/double.

### 11.3 Réduction garantie d'Attaque / Attaque Spéciale

Pour Trop Kick, Skitter Smack et attaques analogues :
- si le move est le meilleur dégât, la branche spécialisée ci-dessous est remplacée par le bonus standard +6/+8 ;
- sinon, si la cible n'a ni Contrary, ni Clear Body, ni White Smoke et possède une attaque du split correspondant (ex. attaque spéciale adverse pour Skitter Smack) : +6 ;
- sinon : +5 ;
- en double, un move de zone reçoit +1 additionnel.

La condition « possède une attaque du split correspondant » est une condition de set adverse, pas simplement le type de dégâts infligés par l'attaque candidate. Elle doit être conservée comme donnée d'entrée distincte.

### 11.4 Acid Spray et baisses de Défense Spéciale de deux stages

Acid Spray et les moves analogues qui réduisent la Défense Spéciale de deux stages reçoivent un +6 additionnel, que le move soit ou non le meilleur dégât, selon le guide.

La formulation publiée dit « additional +6 » : conserver ce bonus dans une couche distincte du meilleur dégât et du K.-O. ; ne pas le convertir en score total. Les conditions exactes de talent, d'immunité et de cumul doivent être vérifiées avec une source d'implémentation avant une reproduction stricte.

### 11.5 Attaques de sacrifice et moves de soutien sacrificiels

Pour Explosion, Self-Destruct, Misty Explosion et Memento, le score rapporté dépend des PV actuels du Pokémon IA :
- moins de 10 % : +10 ;
- moins de 33 % : +8 (~70 %) ou +0 (~30 %) ;
- moins de 66 % : +7 (50 %) ou +0 (50 %) ;
- sinon : +7 (~5 %) ou +0 (~95 %).

Restrictions rapportées :
- move inutilisé si la cible est immunisée ;
- move inutilisé si le Pokémon IA est son dernier Pokémon et que le joueur en possède plus d'un ;
- si les deux camps sont à leur dernier Pokémon : -1 au score.

Cette branche est distincte du calcul générique de dégâts : les valeurs dépendent des PV de l'utilisateur et de l'état des équipes. Les seuils sont formulés « less than » ; les valeurs exactement à 10 %, 33 % et 66 % ne sont pas établies par le texte.

### 11.6 Terrain et écrans

- **Electric / Psychic / Grassy / Misty Terrain :** +9 si l'IA tient Terrain Extender, sinon +8.
- **Light Screen / Reflect :** base +6. Si le joueur possède une attaque du split contré par l'écran et que l'IA tient Light Clay, +1 ; un autre +1 est appliqué 50 % du temps selon la branche publiée.

Les règles ne disent pas ici comment chaque terrain est pondéré en fonction des Pokémon de réserve, de la durée ou des synergies de l'équipe. Le score publié ne doit pas être présenté comme une fonction exhaustive de l'utilité du terrain.

### 11.7 Protect / King's Shield : conditions détaillées

Le guide primaire précise les modificateurs suivants sur la base +6 :
- IA affectée par Poison, Burn, Curse, Infatuation, Perish Song, Leech Seed ou Yawn : -2 ;
- joueur affecté par l'un de ces effets : +1 ;
- premier tour de l'IA sur le terrain en combat simple : -1 ;
- ne protège pas si les dégâts secondaires après Protect (météo, statut, etc.) mettent l'IA K.-O. ;
- si Protect a été utilisé au tour précédent : 50 % de chance d'appliquer -20 ;
- si Protect a été utilisé lors des deux tours précédents : -20 / ne protège pas ;
- King's Shield est décrit comme équivalent à Protect pour l'IA, sans scoring distinct.

Un cas particulier observé pour un combat double Clifford/Macey attribue apparemment +8 supplémentaire à Protect de Passimian, lié à Receiver et Huge Power du partenaire. Le guide présente ce cas comme une observation (« appears ») : le classer comme cas particulier à confiance limitée, non comme règle générale de Protect.

### 11.8 Moves dépendants du partenaire en double

Le guide donne plusieurs branches spécifiques au partenaire :
- **Fling :** si l'effet de l'objet augmente la Vitesse de la cible et que le partenaire de l'IA a Weakness Policy, avec Fling super efficace : +12 ; si l'effet augmente la Vitesse mais sans cette combinaison : +9.
- **Role Play :** +9 si le partenaire possède Huge Power, Pure Power, Protean ou Tough Claws et que l'utilisateur ne possède aucune de ces capacités ; sinon -20.
- **Shadow Sneak / Aqua Jet / Ice Shard :** si le partenaire tient Weakness Policy et que le move est super efficace sur ce partenaire : score total +12.
- **Earthquake / Magnitude :** +2 si le partenaire n'est pas au sol ou utilise Magnet Rise et agit avant l'utilisateur ; -10 si le partenaire sera touché et est Fire, Poison, Electric ou Rock ; -3 s'il sera touché et n'appartient pas à ces types. Le test de pénalité ne s'applique pas si le partenaire est immunisé à Earthquake.
- **Helping Hand / Follow Me :** +6, mais non utilisés si le partenaire choisit aussi l'un de ces moves ou un move de statut.
- **Coaching :** détail et progression par stages déjà au §8.10 ; le guide primaire précise +1 environ 80 % du temps, donnant +8 environ 20 % du temps et +9 environ 80 % lorsque le partenaire est à +0/+0.
- **Fake Out :** +9 si c'est le premier tour de l'IA sur le terrain et si la cible ne possède ni Shield Dust ni Inner Focus.

Ces cas ne sont applicables qu'en double et montrent que le score dépend du plan simultané du partenaire. Ils ne doivent pas être convertis en simples bonus du Pokémon actif.

### 11.9 Baton Pass, Imprison, Substitute et autres utilitaires

- **Imprison :** +9 si le Pokémon joueur possède au moins une attaque en commun avec le Pokémon IA ; sinon -20.
- **Baton Pass :** +14 si une réserve est encore disponible et que l'IA possède Substitute ou au moins un stage de statistique augmenté ; -20 si l'IA est son dernier Pokémon ; +0 si une réserve existe mais sans Substitute ni boost.
- **Substitute :** base +6 ; +2 si le joueur dort ; +2 si le joueur est sous Leech Seed et que l'IA est plus rapide ; pénalité -1 avec 50 % de probabilité ; -8 si le joueur possède une attaque sonore ; inutilisé (-20) si l'IA est à 50 % PV ou moins ou si le joueur possède Infiltrator.
- **Destiny Bond :** si l'IA est plus rapide et est mise K.-O. par le joueur : +7 (~81 %) / +6 (~19 %) ; si l'IA est plus lente : +5 (50 %) / +6 (50 %).
- **Meteor Beam :** +9 avec Power Herb ; sinon -20.
- **Focus Energy / Laser Focus :** +7 si l'IA possède Super Luck, Sniper, Scope Lens ou une attaque à taux de critique élevé ; sinon +6. Non utilisés contre Shell Armor ou Battle Armor.
- **Fake Out :** voir §11.8 ; ne pas confondre le bonus du premier tour avec la priorité générique.

### 11.10 Divergence Toxic : formulation primaire et secondaire

La lecture directe de la copie primaire confirme cette formulation :
- base +6 ;
- dans environ 38 % des évaluations, si l'IA ne peut pas mettre K.-O. le joueur, vérifier si la cible peut être empoisonnée et possède plus de 20 % PV ;
- si la cible n'a aucune attaque offensive : +1 ;
- si l'IA possède Hex, Venom Drench ou Merciless : +2 ; sinon +1 ;
- environ 62 % des évaluations : aucun bonus supplémentaire.

La copie secondaire reformule cette branche en citant également Venoshock et indique que certaines vérifications attendues ont été retirées à cause d'un bug. La formulation primaire consultée ne mentionne pas Venoshock dans la liste des synergies Toxic. Conclusion : la divergence est réelle et localisée ; pour la transcription fidèle du guide primaire, conserver Hex/Venom Drench/Merciless et marquer Venoshock comme non confirmé dans cette branche. Ne pas déduire si le code runtime utilise la version initiale, une version corrigée ou une version différente.

### 11.11 Couverture et priorisation des fixtures

Les familles nouvellement explicitées à couvrir sont :
1. priorités offensives sous menace de K.-O. ;
2. réduction de vitesse avec et sans meilleur dégât, immunités de stage et doubles ;
3. réduction d'Attaque/Attaque Spéciale garantie et moves de zone ;
4. Acid Spray / baisse de Défense Spéciale de deux stages ;
5. sacrifice selon PV et composition des équipes ;
6. terrain et écrans avec objets ;
7. Protect selon statuts, premier tour, dégâts résiduels et historique ;
8. coordination partenaire pour Fling, Role Play, attaques sur partenaire et Earthquake ;
9. Fake Out, Helping Hand, Follow Me, Coaching ;
10. Imprison, Baton Pass, Substitute, Destiny Bond, Meteor Beam et Focus Energy.

**Statut :** extraction documentaire complémentaire du guide primaire effectuée ; les règles et valeurs restent des observations de la source Run & Bun, non approuvées pour Sunset Arise ; aucune fixture n'a été exécutée et aucun runtime n'a été testé.


## 12. Recoupement indépendant par un calculateur communautaire — limites et écarts

Une troisième source technique a été inspectée : [SynchEleven/rnb-calc-ultimate](https://github.com/SynchEleven/rnb-calc-ultimate), notamment `calc/src/ai.ts`, `src/js/battle_planner_logic.js` et son README. Il s'agit d'un calculateur communautaire/reconstruction, pas du code source du jeu Run & Bun ni d'une preuve de l'implémentation originale. Cette source est utile pour vérifier qu'une interprétation du guide est techniquement plausible et pour repérer les zones fragiles ; elle ne doit pas remplacer le guide primaire.

### 12.1 Pipeline offensif et probabilités

Le code `calc/src/ai.ts` matérialise les branches « meilleur dégât » en deux valeurs : +6 avec une probabilité de 0,8 et +8 avec une probabilité de 0,2. Il combine ensuite les distributions des jets de dégâts des moves afin de déterminer quel move obtient la valeur maximale. Les égalités de dégâts maximaux peuvent donner le statut de meilleur dégât à plusieurs moves ; un move qui met K.-O. reçoit aussi le bonus générique correspondant à l'ordre de vitesse/priorité. Cette structure recoupe le guide sur les valeurs +6/+8, le meilleur dégât et les bonus de K.-O.

Point de prudence : le code utilise des distributions et des combinaisons de probabilités, pas un simple score moyen. Une adaptation qui remplacerait les branches par une espérance unique effacerait la distribution des choix et pourrait modifier les égalités. La source n'établit toutefois pas que le runtime original suit exactement cette implémentation.

### 12.2 Exceptions de K.-O. et limites reconnues par le calculateur

Le code distingue des scores de K.-O. ordinaires et des scores d'exception pour Relic Song, Meteor Beam, Future Sight et les moves de trapping. Il contient aussi un TODO explicite indiquant que le contrôle K.-O. doit être retravaillé pour Explosion, Final Gambit et Rollout. Cela recoupe notre séparation documentaire entre dégâts ordinaires et moves spéciaux, mais révèle une limite importante : le calculateur lui-même ne prétend pas couvrir parfaitement toutes les branches de sacrifice/attaque spéciale.

Le README énumère également comme limites connues : multi-coups incomplets, gestion K.-O. d'Explosion/Final Gambit/Rollout à retravailler, critiques à revoir, Tail Glow à tester, Flame Charge sans consensus, Sleep Talk/Shore Up non implémentés, ainsi que de nombreux TODO en double (Icy Wind/Electroweb, spread, Protect, Tailwind, Helping Hand, Trick Room, Coaching et sélection générale). Ces lacunes interdisent d'utiliser le calculateur comme oracle complet pour le profil fidèle.

### 12.3 Récupération : confirmation utile des frontières

La fonction `shouldAIRecover` du calculateur confirme plusieurs frontières visibles dans le guide : toxicité bloque la récupération dans la branche examinée ; les PV sont convertis en pourcentage entier ; les cas rapides utilisent les bornes <66 % et ≤40 % ; les cas lents utilisent <50 % et <70 %, avec une probabilité intermédiaire de 0,75 dans cette reconstruction. Le code compare aussi les dégâts maximums du joueur au soin projeté.

Cela renforce la transcription des branches, mais fait apparaître une différence de granularité : le calculateur retourne une probabilité de vérité (0, 0,5, 0,75, 1), utilisée ensuite pour pondérer la distribution des scores de récupération. Cette représentation est compatible avec le guide sans démontrer que le moteur original exécute les mêmes étapes, ni que les bornes ont été testées sur le jeu.

### 12.4 Post-KO : recoupement et différences de départage

Le fichier `battle_planner_logic.js` expose un calcul `scoreAISwitchIn` reprenant les catégories +5 à -1 et les cas Ditto/Wynaut/Wobbuffet. Il classe les candidats par score décroissant et conserve le premier candidat lorsqu'un score est strictement supérieur au meilleur courant : les égalités restent donc dans l'ordre initial du tableau, ce qui est cohérent avec le départage par ordre d'équipe décrit par la transcription secondaire.

Écarts à ne pas masquer :
- Ditto reçoit directement +2 dans cette reconstruction.
- Wynaut/Wobbuffet obtiennent +2 sauf s'ils sont plus lents et mis K.-O. en un coup, cas où le code retourne 0 ; cela correspond à la formulation du calculateur, mais pas exactement à une preuve de la feuille Post-KO d'origine.
- La comparaison de vitesse du chemin ordinaire utilise `>` pour « plus rapide », alors que le cas Wynaut/Wobbuffet utilise `>=`. Cette asymétrie de frontière doit être gardée comme détail d'implémentation du calculateur, pas normalisée en règle Run & Bun sans preuve.

### 12.5 Tableau de confiance actualisé

| Sujet | Guide primaire | Calculateur communautaire | Conclusion P2 |
|---|---|---|---|
| Meilleur dégât +6/+8 à 80/20 | Documenté | Reproduit explicitement | Confiance de transcription renforcée ; runtime original non prouvé |
| Bonus de K.-O. selon vitesse/priorité | Documenté | Reproduit | Recoupement technique, non preuve du jeu |
| Distribution des scores | Pas tous les détails d'ordre | Distributions combinées explicitement | Ne pas réduire à une espérance unique |
| Moves spéciaux de K.-O. | Branches spécifiques documentées | TODO/limites reconnues | Couverture incomplète du calculateur |
| Récupération | Branches et seuils publiés | Fonction et probabilités codées | Recoupement utile, bornes/runtime non prouvés |
| Post-KO | Transcription secondaire | Calcul de score codé | Cohérence partielle ; source originale non vérifiée |
| Doubles | Guide décrit plusieurs interactions | README liste de nombreux TODO | Ne pas traiter le calculateur comme validation du double |
| Multi-coups / critiques | Guide incomplet sur certains détails | Limites explicitement reconnues | Non vérifié pour une fidélité stricte |

### 12.6 Conséquences pour les deux profils

1. **Profil inspiré :** le calculateur peut servir de référence secondaire pour la structure de distribution, le pipeline meilleur dégât/K.-O. et les cas de récupération, mais P1 doit toujours choisir les paramètres et le périmètre.
2. **Profil fidèle documenté :** seules les branches recoupées et applicables peuvent être candidates ; les TODO, divergences et approximations du calculateur restent des exclusions ou des points non vérifiés.
3. **Aucun transfert automatique :** le calculateur est basé sur l'écosystème Run & Bun/Emerald et ne démontre pas la compatibilité avec les mécaniques Gen 9 de Sunset Arise.
4. **Pas d'autorité fonctionnelle déplacée :** ce recoupement n'approuve aucun coefficient, seuil, connaissance de l'équipe adverse, comportement de switch ou politique RNG pour Sunset Arise. P1 garde ces arbitrages.

**Statut :** inspection statique de code et documentation communautaires ; aucun exécutable du calculateur n'a été lancé ; aucune comparaison runtime Run & Bun n'a été effectuée ; aucune fixture Sunset Arise n'a été exécutée.

## 13. Audit arithmétique des couches et trace de branches — 22 décembre 2026

Cette section transforme les valeurs déjà transcrites en vecteurs de vérification lisibles. Elle vérifie les additions et les sémantiques « additif » versus « total spécial » ; elle ne résout pas les ambiguïtés de la source.

### 13.1 Vecteurs arithmétiques vérifiables

| ID documentaire | Préconditions strictes | Composantes rapportées | Total à vérifier |
|---|---|---:|---:|
| CALC-OFF-01 | Move ordinaire meilleur dégât, sans K.-O. | +6 (80 %) ou +8 (20 %) | +6 / +8 |
| CALC-OFF-02 | Même branche, K.-O. lent | +6/+8 puis +3 | +9 / +11 |
| CALC-OFF-03 | Même branche, K.-O. rapide ou égalité vitesse selon le guide | +6/+8 puis +6 | +12 / +14 |
| CALC-OFF-04 | K.-O. lent avec talent de boost admissible | +6/+8 +3 +1 | +10 / +12 |
| CALC-OFF-05 | K.-O. rapide avec talent de boost admissible | +6/+8 +6 +1 | +13 / +15 |
| CALC-SP-01 | Pursuit K.-O., IA plus lente | +10 Pursuit +3 K.-O. lent | +13 avant couche meilleur dégât éventuelle |
| CALC-SP-02 | Pursuit non-K.-O., cible sous 40 %, branche probabiliste | +8 dans 50 % des évaluations, sinon 0 | +8 / 0 spécial |
| CALC-SP-03 | Fell Stinger K.-O., Attaque non max, IA rapide | total spécial +21 (80 %) / +23 (20 %) | +21 / +23, sans addition générique automatique |
| CALC-SP-04 | Fell Stinger K.-O., Attaque non max, IA lente | total spécial +15 (80 %) / +17 (20 %) | +15 / +17, sans addition générique automatique |
| CALC-SP-05 | Relic Song, Meloetta forme de base | +10 spécial, K.-O. générique potentiellement séparé | +10 avant K.-O. |
| CALC-SP-06 | Rollout | score fixe +7 ; exclusions génériques documentées | +7 |
| CALC-SP-07 | Future Sight | +8 ou +6 spécial, K.-O. générique potentiellement séparé | +8 / +6 avant K.-O. |

Les totaux +10/+12 et +13/+15 sont de simples additions des composantes explicitement décrites. Ils ne démontrent pas la fréquence d'application du talent ni l'ordre runtime des tirages.

### 13.2 Distribution probabiliste : conserver les issues, pas seulement la moyenne

Pour le seul choix documenté +6 à 80 % / +8 à 20 %, l'espérance arithmétique serait 6 × 0,8 + 8 × 0,2 = 6,4. 6,4 n'est pas un score documenté par Run & Bun. La trace doit conserver les deux issues et leurs probabilités ; la moyenne ne peut remplacer la distribution, notamment lorsque plusieurs actions sont comparées ou que les tirages sont corrélés/réutilisés.

Même principe pour les branches +8/0 à 50/50, +7/0, soins 50/50 ou 75/25 : ne pas convertir en score fractionnaire ni supposer l'indépendance entre évaluations.

### 13.3 Sémantique des scores : contrôle anti-double-addition

Chaque composante future doit être étiquetée comme BASE (score de base), ADDITIVE (bonus/pénalité cumulable), TOTAL_OVERRIDE (total spécial), EXCLUSION (bloque une couche générique) ou CONDITIONAL_UNKNOWN (source insuffisante).

- Pursuit +10 et Future Sight +6/+8 sont décrits comme spéciaux additifs dans leurs branches.
- Fell Stinger +21/+23 ou +15/+17 est libellé « score total » ; ne pas ajouter automatiquement meilleur dégât et K.-O.
- Rollout +7 exclut les vérifications génériques indiquées.
- Explosion et Final Gambit : barème spécial complet non établi par la source consultée ; valeur inconnue, et non zéro.
- Les attaques de piégeage ont leur propre traitement de meilleur dégât +6/+8 ; éviter le doublon avec le bonus standard.

### 13.4 Frontières numériques non résolues

| Sujet | Frontière ou ambiguïté | À conserver |
|---|---|---|
| PV / soin | sous 40 %, 50 %, 66 %, 70 %, 85 % et PV max | opérateur strict/inclusif et arrondi des PV non uniformément démontrés |
| Sacrifice | sous 10 %, 33 %, 66 % PV | égalités exactes non définies |
| Toxic | cible au-dessus de 20 % PV | valeur exacte 20 % et arrondi non prouvés |
| Vitesse | égalité favorable à l'IA pour le K.-O. selon le guide | ne pas généraliser aux autres routines |
| Post-KO | plus rapide / plus lent | transcription secondaire et calculateur divergent sur certains opérateurs |
| RNG | probabilités multiples dans un même move | ordre, indépendance, portée et réutilisation inconnus |

### 13.5 Conditions minimales d'une trace numérique exploitable

Une fixture future doit conserver l'état complet (move, cible, partenaire, forme, talent, objet, statuts, stages, météo/terrain, vitesses effectives, priorité et historique), le calcul de dégâts, l'admissibilité des branches, chaque tirage RNG avec provenance, les composantes étiquetées, le score final, les concurrents et le départage. La seed de résolution ne doit jamais être visible par l'IA.

Conclusion : les additions ci-dessus sont cohérentes avec les composantes textuelles explicites. Cela ne démontre ni l'exhaustivité du guide, ni l'identité du calcul runtime, ni la compatibilité Gen 9. Vecteurs documentaires candidats uniquement ; aucune fixture exécutée ou approuvée par P1.

## 14. Registre des paramètres et branches — provenance et adoption

Ce registre convertit les constats des §§13.1–13.5 en unités de configuration traçables. Les valeurs Run & Bun ci-dessous sont des références documentaires externes, jamais des paramètres Sunset Arise adoptés. Les identifiants RB107-* sont des clés de traçabilité candidates, non des noms runtime réservés.

### 14.1 Catalogue des branches

| ID candidat | Famille | Référence documentaire 1.07 | Type | Statut Sunset Arise | Gate requis |
|---|---|---|---|---|---|
| RB107-OFF-BEST-DAMAGE | Meilleur dégât | +6 (~80 %) ou +8 (~20 %) | BASE / distribution | PENDING_OWNER | B5-DEC-03 ; confirmer conditions et distribution, ne pas remplacer par la moyenne +6,4. |
| RB107-OFF-SLOW-KO | K.-O. cible plus lente | +3 additionnel ; totaux simples +9/+11 | ADDITIVE | PENDING_OWNER | B5-DEC-03 ; priorité, vitesse et cumul. |
| RB107-OFF-FAST-KO | K.-O. cible plus rapide | +6 additionnel ; totaux simples +12/+14 | ADDITIVE | PENDING_OWNER | B5-DEC-03 ; exception priorité et prédicat vitesse. |
| RB107-OFF-KO-ABILITY | Talent conditionnel K.-O. | +1 dans les cas documentés | ADDITIVE conditionnel | PENDING_OWNER | B5-DEC-03 ; talent, déclencheur et non-cumul. |
| RB107-SP-PURSUIT-KO | Poursuite, K.-O. | +10 dans le vecteur K.-O. lent avant cumul conditionnel | CONDITIONAL_UNKNOWN | SOURCE_UNRESOLVED | B5-DEC-02/03 ; relation avec meilleur dégât à clarifier. |
| RB107-SP-PURSUIT-NONKO | Poursuite, non-K.-O. | Cible sous 40 % PV : +8 avec 50 %, sinon 0 | Distribution conditionnelle | PENDING_OWNER | B5-DEC-02/03 ; opérateur, RNG, Gen 9. |
| RB107-SP-FELL-STINGER | Dard-Nuée | Total spécial +21/+23 (rapide), +15/+17 (lente) | TOTAL_OVERRIDE | SOURCE_UNRESOLVED | B5-DEC-02/03 ; ne pas ajouter automatiquement le score générique. |
| RB107-SP-ROLLOUT | Roulade | +7 fixe ; contrôles génériques exclus selon la source | TOTAL_OVERRIDE / EXCLUSION | SOURCE_UNRESOLVED | B5-DEC-02 ; portée exacte de l'exclusion. |
| RB107-SP-RELIC-SONG | Chant Antique | +10 spécial avant éventuelle couche K.-O. | CONDITIONAL_UNKNOWN | SOURCE_UNRESOLVED | B5-DEC-02/03 ; règle de cumul à sourcer. |
| RB107-SP-FUTURE-SIGHT | Prescience | +8/+6 spécial avant éventuelle couche K.-O. | CONDITIONAL_UNKNOWN | SOURCE_UNRESOLVED | B5-DEC-02/03 ; conditions et cumul à confirmer. |
| RB107-RECOVERY-THRESHOLDS | Soin | Seuils rapportés sous 40/50/66/70/85 % et PV max | Prédicats | SOURCE_UNRESOLVED | B5-DEC-04 ; opérateurs, arrondis, vitesse. |
| RB107-POSTKO-RANK | Remplacement Post-KO | Barème discret -1 à +5 rapporté dans le brief | Sous-système distinct | PENDING_OWNER | B5-DEC-05/06 ; divergence de source, bonus espèce et roster. |
| RB107-VOLUNTARY-SWITCH | Switch volontaire | Actions ≤ -5, actif ≥50 % PV, chance 50 % selon le guide | Filtre probabiliste | PENDING_OWNER | B5-DEC-07/08 ; frontières, exclusions et doubles. |
| RB107-TIEBREAK | Égalités | Aléatoire parmi scores égaux selon documentation consultée | Politique RNG | PENDING_OWNER | B5-DEC-09 ; source RNG et reproductibilité. |

### 14.2 Affectation aux deux profils

| Famille | Profil inspiré | Cible fidèle documentaire | Dépendance |
|---|---|---|---|
| Pipeline candidats/légalité | Obligatoire | Obligatoire | Même autorité moteur et mêmes règles de légalité. |
| Scoring offensif générique | Sous-ensemble choisi par P1 | Branches documentées applicables et sourcées | B5-DEC-01/02/03. |
| Branches spéciales | Inclusion décidée par P1 | Seulement si préconditions et cumul établis | B5-DEC-01/02 ; anti-double comptage. |
| Soin/non offensif | Familles choisies par P1 | Règles publiées applicables | B5-DEC-04 ; admissibilité distincte du score. |
| Post-KO | Politique distincte à arbitrer | Politique distincte à arbitrer | B5-DEC-05/06. |
| Switch volontaire | Politique distincte à arbitrer | Politique distincte à arbitrer | B5-DEC-07/08. |
| Doubles | Évaluation conjointe ; switch ouvert | Évaluation conjointe ; switch ouvert | B5-DEC-08 et contenu Gen 9. |
| Information/scouting | Frontière conservatoire | Frontière conservatoire | P1-11-A/B ; aucune omniscience implicite. |
| Égalités/RNG | À approuver | À approuver | B5-DEC-09 ; seed non exposée à l'agent. |

### 14.3 Métadonnées obligatoires d'un paramètre activable

Chaque valeur adoptée doit enregistrer : parameter_id, profile_id, profile_version, valeur ou distribution, unité/domaine, opérateur de frontière, type de cumul, conditions d'éligibilité, exclusions, génération/format, source et passage exact, confiance, décision P1/propriétaire, date et fixture(s) de conformité. Les distributions conservent chaque issue et sa probabilité ; aucune espérance ne remplace le résultat discret.

Les champs incomplets restent SOURCE_UNRESOLVED, PENDING_OWNER, CONTENT_UNCONFIRMED ou ENGINE_DEPENDENT. Une valeur sans provenance, approbation et fixture de conformité reste non activable.

### 14.4 Limites

Ce registre ne crée aucun paramètre runtime, aucune fixture avec état inventé et aucun résultat attendu supplémentaire. Il prépare le transfert des arbitrages vers les configurations et CMP-OFF-01 à CMP-REPLAY-13. Les décisions B5 et P1-11-A/B restent ouvertes dans P1_11_B5_RUN_AND_BUN_AI_PROFILE_DECISION_BRIEF.md §13. Aucune fixture exécutée, calibration ou fidélité runtime démontrée.


## 15. Registre initial des vecteurs numériques — paquet documentaire V0

**Statut du paquet :** vecteurs arithmétiques documentaires candidats ; aucun n'est une fixture de combat exécutable. Ce registre instancie uniquement les opérations déjà décrites au §13. Les références internes §13.1–13.4 sont la base de calcul ; la provenance externe demeure le guide Croven Run & Bun 1.07 (source primaire déclarée au début du document), avec les réserves de confiance du §12.5. Les nombres sont des valeurs rapportées par la source, non des paramètres Sunset Arise approuvés.

### 15.1 Vecteurs arithmétiques avec oracle limité

| Vector ID | Entrées / prédicat documentaire | Composantes typées | Sortie attendue limitée | Statut |
|---|---|---|---|---|
| `RB107-VEC-OFF-01` | Branche meilleur dégât, issue basse | BASE +6 | +6 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-02` | Branche meilleur dégât, issue haute | BASE +8 | +8 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-03A` | Meilleur dégât issue basse + K.-O. lent | BASE +6 ; ADDITIVE +3 | +9 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-03B` | Meilleur dégât issue haute + K.-O. lent | BASE +8 ; ADDITIVE +3 | +11 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-04A` | Meilleur dégât issue basse + K.-O. rapide | BASE +6 ; ADDITIVE +6 | +12 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-04B` | Meilleur dégât issue haute + K.-O. rapide | BASE +8 ; ADDITIVE +6 | +14 | CANDIDATE / arithmétique seulement |
| `RB107-VEC-OFF-05A` | K.-O. lent + talent admissible | BASE +6 ; ADDITIVE +3 ; ADDITIVE conditionnel +1 | +10 si prédicat talent vrai | CANDIDATE / prédicat non testé |
| `RB107-VEC-OFF-05B` | K.-O. lent + talent admissible, issue haute | BASE +8 ; ADDITIVE +3 ; ADDITIVE conditionnel +1 | +12 si prédicat talent vrai | CANDIDATE / prédicat non testé |
| `RB107-VEC-OFF-06A` | K.-O. rapide + talent admissible | BASE +6 ; ADDITIVE +6 ; ADDITIVE conditionnel +1 | +13 si prédicat talent vrai | CANDIDATE / prédicat non testé |
| `RB107-VEC-OFF-06B` | K.-O. rapide + talent admissible, issue haute | BASE +8 ; ADDITIVE +6 ; ADDITIVE conditionnel +1 | +15 si prédicat talent vrai | CANDIDATE / prédicat non testé |

Pour les deux premières lignes, la distribution rapportée est 80 % / 20 %. Ce registre ne prescrit aucun tirage, ne crée pas de seed et ne démontre pas l'indépendance entre plusieurs décisions. Les lignes talent ne prouvent que l'addition conditionnelle si l'éligibilité est déjà établie.

### 15.2 Vecteurs spéciaux à oracle conditionnel ou incomplet

| Vector ID | Branche source rapportée | Sémantique conservée | Ce qui peut être affirmé | Ce qui reste sans oracle |
|---|---|---|---|---|
| `RB107-VEC-SP-01` | Pursuit K.-O. lent : +10 spécial puis +3 K.-O. lent | CONDITIONAL_UNKNOWN sur la relation au meilleur dégât | +13 avant une éventuelle couche meilleur dégât | Cumul exact, vitesse, priorité et disponibilité du move |
| `RB107-VEC-SP-02` | Pursuit non-K.-O., cible sous 40 % : +8 dans 50 %, sinon 0 | Distribution conditionnelle | Issues +8 / 0, chacune rapportée à 50 % | Opérateur « sous », arrondi PV, éligibilité, corrélation RNG |
| `RB107-VEC-SP-03` | Fell Stinger, K.-O., Attaque non max, rapide | TOTAL_OVERRIDE | +21 (80 %) / +23 (20 %) | Disponibilité, préconditions Gen 9, source complète du total |
| `RB107-VEC-SP-04` | Fell Stinger, K.-O., Attaque non max, lente | TOTAL_OVERRIDE | +15 (80 %) / +17 (20 %) | Disponibilité, préconditions Gen 9, source complète du total |
| `RB107-VEC-SP-05` | Relic Song, forme Meloetta de base | CONDITIONAL_UNKNOWN | +10 spécial avant éventuelle couche K.-O. | Forme/présence dans contenu, relation de cumul |
| `RB107-VEC-SP-06` | Rollout | TOTAL_OVERRIDE / EXCLUSION | +7 fixe ; contrôles génériques exclus dans la branche décrite | Portée exhaustive des exclusions et applicabilité |
| `RB107-VEC-SP-07` | Future Sight | CONDITIONAL_UNKNOWN | +8 ou +6 spécial avant éventuelle couche K.-O. | Prédicat de sélection, état différé, relation de cumul |

Ces lignes sont des fiches de transcription de branches, pas des additions universelles. Aucun score final ne doit être calculé lorsqu'une relation de cumul est marquée inconnue.

### 15.3 Non-vecteurs : probes qui ne doivent pas recevoir de résultat attendu

Les seuils de récupération (40/50/66/70/85 % et PV max), sacrifice (10/33/66 %), Toxic (20 %), égalités de vitesse, priorité, tirages multiples et branches Post-KO restent des probes. Leur transformation en vecteur avec oracle est interdite tant que les opérateurs, arrondis, règles de comparaison, sources contradictoires et dépendances RNG ne sont pas établis. Le calculateur communautaire ne peut pas, à lui seul, faire passer une probe à SOURCE_VERIFIED.

### 15.4 Métadonnées et classement de preuve du paquet V0

- `source_manifest` : guide Croven 1.07, URL et version citées en tête du document ; référence interne précise §13.1–13.4. L'extrait source exact doit être attaché au dossier de preuve avant le statut SOURCE_VERIFIED.
- `content_manifest` : absent ; les vecteurs arithmétiques ne nécessitent pas de données de combat, mais toute conversion en fixture exige un manifeste Sunset Arise.
- `profile_id/profile_version` : non assignés ; aucun profil P1 n'est approuvé.
- `canonical_state_ref`, `info_projection_ref`, `damage_rolls`, `rng_scenario` : non applicables aux seuls calculs algébriques ; obligatoires pour une fixture de combat.
- `expected_ranking/expected_action` : null pour toutes les lignes ; aucun choix d'action ne peut être déduit d'un seul score sans candidats concurrents complets.
- `oracle_class` : ARITHMETIC_ONLY pour §15.1 ; SOURCE_CONDITIONAL pour §15.2 ; NONE / PROBE_ONLY pour §15.3.
- `execution_record` : absent ; aucune exécution n'a eu lieu.

**Disposition :** V0 peut servir à une revue arithmétique documentaire. Le passage à SOURCE_VERIFIED exige l'attachement des passages sources exacts et leur contrôle ; OWNER_APPROVED exige les décisions P1 ; CONTENT_VERIFIED et ENGINE_READY exigent les dépendances du jeu et du banc. Aucun des vecteurs n'est déclaré PASSED/FAILED.


## 16. Registre de preuves source — contrôle externe V1

**Source primaire consultée :** *Pokémon Run and Bun AI Guide 1.07*, document Scribd, [URL de consultation](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07), contenu textuel récupéré le 22 décembre 2026. La copie est consultable, mais l'hébergement Scribd et l'absence ici d'un original signé/versionné limitent la chaîne de provenance. Ce contrôle confirme la transcription de passages visibles ; il ne prouve pas le runtime du jeu.

### 16.1 Index de passages contrôlés

| Passage source (repère textuel) | Éléments contrôlés | État de preuve P2 | Limite |
|---|---|---|---|
| « Common scores to be aware of » | meilleur dégât +6 (80 %)/+8 (20 %), K.-O. lent +9/+11, rapide +12/+14 | SOURCE_VERIFIED — transcription de ce passage | Le guide indique que les égalités de vitesse sont traitées comme favorables à l'IA dans cette section ; ne pas généraliser aux autres routines. |
| « All damaging moves » / « If a damaging move kills » | tirage de dégâts par attaque, bonus meilleur dégât, K.-O. lent +3 et rapide/priorité +6 | SOURCE_VERIFIED — transcription de ces passages | Le calcul de dégâts et l'ordre runtime restent non vérifiés. |
| Note sur les moves sans tirage normal | Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, attaques de piégeage et Future Sight exclus du classement meilleur dégât ; certaines conservent le test K.-O. et leurs bonus propres | SOURCE_VERIFIED — liste et formulation du passage | La liste ne cite pas Pursuit ; son admissibilité au meilleur dégât ne doit donc pas être exclue par analogie. |
| « Future Sight » / « Relic Song » | +8/+6 et +10 ; cumul K.-O. explicitement indiqué | SOURCE_VERIFIED — valeurs et phrase de cumul | Les préconditions exactes et l'applicabilité Sunset Arise restent à confirmer. |
| « Pursuit » | +10 si K.-O. ; non-K.-O. sous 20 % : +10 ; sous 40 % : +8 avec 50 % ; +3 si IA plus rapide ; exemple K.-O. lent +13 = +10 Pursuit +3 K.-O. lent | SOURCE_VERIFIED — transcription ; calcul de branches rapides incomplet | La relation avec le +6/+8 meilleur dégât, la branche K.-O. rapide et le bonus de vitesse séparé ne sont pas explicitement résolus par l'exemple. |
| « Fell Stinger » | total spécial +21/+23 rapide et +15/+17 lent si Attaque non maximale et K.-O. | SOURCE_VERIFIED — valeurs rapportées | Applicabilité move/formes/contenu Gen 9 non prouvée. |
| « Rollout » | score +7 fixe | SOURCE_VERIFIED — valeur rapportée | Ne pas inférer d'autres exclusions au-delà de celles explicitement documentées. |
| « Should AI Recover function » | soin standard 50 %, météo 67 %, Rest 100 % ; poison, comparaison dégâts/soin, branches vitesse et seuils rapportés | SOURCE_VERIFIED — transcription des conditions publiées | Les opérateurs stricts, arrondis et ordre précis ne sont pas tous explicités ; restent des probes de frontière. |

### 16.2 Réconciliation obligatoire — Pursuit

Le §15.2 V0 résume le cas « Pursuit K.-O. lent » à +10 spécial +3 K.-O. lent = +13. Ce total est directement illustré par le guide. Toutefois, le même guide :
1. décrit séparément le bonus générique de K.-O. (+3 lent ; +6 rapide ou priorité dans la condition décrite) ;
2. décrit un bonus de vitesse Pursuit de +3 lorsque l'IA est plus rapide ;
3. ne cite pas Pursuit dans sa liste des attaques exclues du tirage de meilleur dégât ;
4. donne uniquement l'exemple explicite du K.-O. lent à +13.

En conséquence, **+13 est SOURCE_VERIFIED comme exemple lent**, mais il ne constitue pas un oracle complet pour les cas rapides, les issues +6/+8 de meilleur dégât, ou le cumul simultané du bonus de vitesse Pursuit. Aucun total rapide n'est publié dans ce registre. Le vecteur RB107-VEC-SP-01 conserve donc le statut SOURCE_CONDITIONAL pour sa généralisation ; un sous-cas explicite « slow KO +13 » peut être marqué SOURCE_VERIFIED au seul niveau transcription/arithmetic-only.

Ne pas conclure que le bonus de vitesse +3 s'ajoute automatiquement au K.-O. rapide, ni qu'il est déjà inclus dans le +6 générique : le passage ne tranche pas assez clairement la composition complète. Une clarification source supplémentaire ou un arbitrage documenté est requis.

### 16.3 Distinction des niveaux de preuve

- **SOURCE_VERIFIED** dans ce registre signifie seulement que les valeurs et conditions indiquées sont présentes dans le passage public consulté et que leur transcription a été contrôlée.
- Cela ne signifie pas **OWNER_APPROVED** pour Sunset Arise, **CONTENT_VERIFIED** pour les données Gen 9, ni **ENGINE_READY**.
- Le calculateur communautaire du §12 est une corroboration secondaire et ne remplace pas cette source.
- Les références URL et repères de section ci-dessus sont enregistrés ; l'archivage d'une copie stable/empreinte du document source reste souhaitable pour la reproductibilité documentaire.

**Disposition V1 :** meilleur dégât, bonus génériques de K.-O., liste des exceptions, valeurs explicites Relic Song/Future Sight, exemple Pursuit lent, Fell Stinger, Rollout et branches Recovery sont confirmés comme transcriptions du guide 1.07 consulté. Les cas de cumul non résolus, les seuils aux frontières, les données Sunset Arise, les choix P1 et le runtime demeurent non validés.


## 17. Audit des branches non offensives — preuves documentaires V1

**Source consultée :** guide public *Pokémon Run and Bun (1.07) AI document*, attribution Croven, [copie Scribd](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07) et copie indexée sous le titre *Run and Bun AI Strategy Guide* ([Scribd](https://www.scribd.com/document/904097426/AI-Document-for-RnB-1-07)). Les deux pages exposent du texte concordant sur plusieurs familles. Elles ne constituent pas deux sources indépendantes : elles semblent être des copies/présentations du même guide. Les statuts ci-dessous portent sur la transcription publique, pas sur le runtime ni sur Sunset Arise.

### 17.1 Registre des familles et des règles observables

| Famille | Règle / score rapporté dans le guide | Filtre / dépendance rapporté | État documentaire et réserve |
|---|---|---|---|
| Protection (Protect / King's Shield) | Base +6 ; -2 si l'IA subit certains dégâts/statuts persistants ; +1 si la cible en subit ; -1 au premier tour de sortie hors doubles | Refus si dégâts secondaires mettent K.-O. ; après Protect au tour précédent, 50 % de refus ; après deux tours consécutifs, refus | SOURCE_VERIFIED pour transcription ; frontières et interactions de format non testées |
| Pièges d'entrée (Stealth Rock, Spikes, Toxic Spikes) | Premier tour de sortie : +8 (25 %)/+9 (75 %) ; sinon +6 (25 %)/+7 (75 %) | -1 si le piège correspondant est déjà présent | SOURCE_VERIFIED ; conditions d'entrée et disponibilité de move à vérifier dans contenu Gen 9 |
| Sticky Web | Premier tour : +9 (25 %)/+12 (75 %) ; sinon +6 (25 %)/+9 (75 %) | Le guide présente ce score comme branche dédiée | SOURCE_VERIFIED ; applicability/content non prouvée |
| Tailwind | +9 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur sur le terrain ; sinon +5 | Dépend du champ en doubles | SOURCE_VERIFIED ; portée exacte du test et durée non vérifiées |
| Trick Room | +10 si l'IA ou son partenaire est plus lent qu'un Pokémon joueur ; sinon +5 ; -20 si déjà active | État de terrain et partenaires | SOURCE_VERIFIED ; ordre des conditions à préserver |
| Helping Hand / Follow Me | +6 | Refus si le partenaire utilise aussi cette action ou une attaque de statut | SOURCE_VERIFIED ; interaction exacte des cibles et priorité moteur inconnues |
| Coaching | +6, augmentations basées sur les stages Attaque/Défense du partenaire ; +1 aléatoire rapporté ~80 % | Doubles uniquement ; partenaire sans Contrary ; sinon -20 | SOURCE_VERIFIED ; arrondis, plafonds et compatibilité de capacités non validés |
| Statuts paralysants (Thunder Wave, Stun Spore, Glare, Nuzzle) | +8 si une condition tactique (seuil de vitesse après paralysie, Hex/flinch, cible infatuée/confuse) est vraie ; sinon +7 | Immunités, statut existant et effets de terrain relèvent aussi du filtre d'inutilité général | SOURCE_VERIFIED pour liste/score ; conditions exactes de statut à valider |
| Toxic | Base +6 ; dans ~38 % des cas sans K.-O., branche conditionnelle au poison et PV cible >20 %, puis +1 ou +2 selon moves/talent IA ; ~62 % sans bonus | Cible empoisonnable ; bonus lié à Hex, Venom Drench ou Merciless | SOURCE_VERIFIED pour valeurs transcrites ; opérateur du seuil, tirage et indépendance RNG à vérifier |
| Setup général | -20 si la cible peut K.-O. l'IA (sauf Sturdy/Sash actif) ; -20 contre Unaware, avec exceptions explicites | Dépend de l'ensemble des attaques visibles et du calcul K.-O. | SOURCE_VERIFIED pour la règle publiée ; les exceptions exactes et le calcul Gen 9 restent à confirmer |
| Setup offensif / défensif spécialisé | Plusieurs moves ont des scores dédiés et des modificateurs selon incapacité, survie, menace 2HKO/K.-O., stages et nature des attaques adverses | La classification dépend du movepool adverse et de la catégorie de move | SOURCE_VERIFIED au niveau transcription partielle ; ne pas réduire ces branches à « setup général » |
| Taunt | +9 dans des cas précis (notamment Trick Room adverse inactive ; autre cas lié à Defog/Aurora Veil/vitesse dans le guide) ; sinon +5 | Cible et états du terrain | SOURCE_VERIFIED ; la seconde condition est à contrôler sur passage complet avant implémentation |
| Encore | +7 si l'IA est plus rapide et le move adverse est « encouragé » ; si plus lente +6 (50 %)/+5 (50 %) | Refus si cible déjà sous Encore ou premier tour de sortie ; dépend du dernier move adverse | SOURCE_VERIFIED ; liste de moves encouragés non exhaustive |
| Counter / Mirror Coat | Base +6 ; bonus conditionnels +2 ; pénalités probabilistes -1 dans certains cas | Dépend du type de dégâts adverses, Sturdy/Sash, PV et vitesse | SOURCE_VERIFIED ; matrice de types et calcul de K.-O. non exhaustifs |
| Explosion / Self-Destruct / Misty Explosion / Memento | Branches probabilistes dépendant des seuils PV IA (<10, <33, <66 %) ; Memento a des scores propres | Refus si immunité ou certaines configurations de dernier Pokémon ; Memento ne s'utilise pas si dernier Pokémon | SOURCE_VERIFIED ; opérateurs de seuil, exclusions et cas simultanés à confirmer |
| Destiny Bond | +7 (~81 %)/+6 (~19 %) si rapide et menacé ; +5/+6 à 50/50 si lent | Dépend du calcul de vitesse et de la menace K.-O. | SOURCE_VERIFIED ; seed/corrélation RNG inconnues |
| Switch volontaire | filtre de moves inutiles, condition de remplaçant survivant, actif non sous 50 %, puis 50 % de switch | Le guide 1.07 indique single battles only ; doubles sans switch sauf cas niche | SOURCE_VERIFIED pour la description de ce guide ; un autre texte indexé rapporte un bug de sélection du remplaçant. Ne pas fusionner les variantes sans versionnement. |

### 17.2 Récupération — transcription affinée et probes conservées

Le guide indique les pourcentages de soin utilisés par la routine de décision : récupération standard 50 %, météo 67 %, Rest 100 %. La routine renvoie False si l'IA est Toxic ou si l'adversaire inflige au moins autant de dégâts que le soin prévu. Ensuite :
- si l'IA est plus rapide : si l'adversaire peut la mettre K.-O. avant le soin mais plus après, True ; sinon, sous 66 % et au-dessus de 40 %, True/False à 50/50 ; sous 40 %, True ;
- si l'IA est plus lente : sous 70 %, True à 75 %/False à 25 % ; sous 50 %, True ;
- sinon False par défaut.
Le move de récupération reçoit +7 si la routine renvoie True, +5 sinon ; refus à PV max (-20) ou à 85 % et plus (-6). Les soins solaires recalculent avec 50 % si le soleil n'est pas actif ou si la première routine échoue. Rest a des bonus conditionnels liés aux moyens de se réveiller.

**Probes sans oracle :** valeurs exactement égales à 40/50/66/70/85 %, PV entiers/arrondis, Toxic et dégâts égaux au soin, priorité/égalité de vitesse, soin météo sans soleil, interactions Rest/objets/talents. Le texte « below/above » ne justifie pas d'inventer le résultat à la frontière.

### 17.3 Distinguer score, éligibilité et sélection

Le guide décrit explicitement un score pour les actions, mais aussi des refus catégoriques (-20 ou « never used ») et des filtres généraux de moves inutiles. Le modèle de données B5 doit donc conserver au minimum :
1. action candidate et cible(s) possibles ;
2. éligibilité et raison d'exclusion ;
3. branche tactique identifiée ;
4. score de base et composantes conditionnelles/probabilistes typées ;
5. classement et départage.
Un score +6 observé dans une famille ne signifie pas que l'action est nécessairement disponible ou choisie. En doubles, le score peut dépendre du partenaire, de chaque cible et de la projection d'état du terrain.

### 17.4 Gaps et décisions

- Le guide est explicitement non exhaustif ; ses « bad move cases » ne sont pas tous listés.
- Les deux pages Scribd sont des copies du même document, pas des corroborations indépendantes.
- Les seuils et probabilités sont des transcriptions ; leur RNG, leur ordre d'évaluation et leurs corrélations ne sont pas établis.
- Plusieurs règles mentionnent des moves, talents, objets ou mécaniques dont la disponibilité dans Sunset Arise Gen 9 n'est pas confirmée.
- Les règles doubles nécessitent le scheduler B2, l'état conjoint partenaire/cible et la validation des interactions de terrain.
- P1 doit décider quelles familles entrent dans le profil inspiré et définir le périmètre du profil fidèle documentaire. P2 ne choisit pas ces politiques.
- Le statut SOURCE_VERIFIED signifie uniquement que la règle est visible dans le guide consulté ; il ne signifie ni OWNER_APPROVED, ni CONTENT_VERIFIED, ni ENGINE_READY.

**Disposition :** registre documentaire non offensif V1 ajouté. Aucun poids, seuil ou comportement nouveau n'est proposé pour Sunset Arise ; aucun scénario de combat artificiel, test, benchmark ou exécution runtime n'a été créé.


### 17.5 Repères de vérification dans la copie publique consultée

Les repères ci-dessous permettent de retrouver les passages dans la page Scribd ouverte pendant cet audit ([guide 1.07](https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07)) ; les numéros sont les lignes de la transcription HTML consultée, pas des numéros de page du PDF.

| Repères | Passages |
|---|---|
| L62–88 | Auteur, caractère non exhaustif, choix du meilleur score, doubles, connaissance de l'équipe et filtre de move inutile |
| L89–139 | Scores communs, tirage du meilleur dégât, K.-O., exceptions aux dégâts roulés et cumul des boosts |
| L190–205 | Pursuit : bonus K.-O., seuils PV, bonus de vitesse et exemple +13 |
| L207–235 | Fell Stinger, Rollout, Stealth Rock, Spikes, Toxic Spikes, Sticky Web |
| L237–258 | Protect / King's Shield et restrictions de répétition |
| L260–309 | Fling, Role Play, interactions doubles, Imprison, Baton Pass |
| L311–339 | Tailwind, Trick Room, Fake Out, Helping Hand, Follow Me, Final Gambit |
| L341 et suivantes | Terrains, écrans, Substitute, statut, setup, soutien et récupération ; voir les repères de la page source pour chaque sous-section |

**Précision sur la portée :** la copie HTML consultée confirme également que Relic Song et Future Sight conservent les bonus K.-O. (L130–139, L173–184), tandis que Pursuit reçoit son bonus de vitesse +3 indépendamment de ses conditions précédentes (L190–205). L'exemple +13 est celui d'un K.-O. lent ; il ne fixe pas tous les cas de cumul rapide ni l'interaction avec la distribution du meilleur dégât. Les fiches de score doivent conserver ces couches séparées jusqu'à ce qu'un cas complet soit établi.


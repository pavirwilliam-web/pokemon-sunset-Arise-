# B5 — Trace des calculs tactiques Run & Bun 1.07

**Responsable :** P2 / IA2  
**Date :** 21 décembre 2026  
**Statut :** décomposition documentaire des calculs publiés ; non arbitrée par P1 ; non implémentée et non exécutée.  
**Source primaire de règles :** Croven, *Pokémon Run and Bun (1.07) AI document*, https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07 (le guide précise lui-même qu'il n'est pas exhaustif et peut comporter des erreurs/omissions).  
**Source de recoupement consultée :** https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07.  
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

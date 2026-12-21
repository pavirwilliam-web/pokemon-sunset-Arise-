# Run & Bun 1.07 — matrice de scoring vérifiée (première tranche)

**Date :** 21 décembre 2026  
**Périmètre :** transcription structurée des règles observées dans `SynchEleven/rnb-calc-ultimate/calc/src/ai.ts`, blob `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`.  
**Statut :** audit documentaire du code communautaire ; ce document ne prétend pas démontrer à lui seul le comportement exact du jeu original.

## 1. Légende de preuve

- **Guide** : règle ou valeur également rapportée dans le document écrit de Croven.
- **Code observé** : branche effectivement présente dans la réimplémentation communautaire, aux lignes indiquées.
- **Écart / réserve** : code incomplet, TODO explicite, hypothèse du contributeur ou règle qui nécessite une confrontation au guide / à une observation en jeu.
- Les scores sont des unités relatives de préférence, pas des probabilités directes. Une ligne « +6, 80 % » décrit une branche de score/probabilité, pas une chance de sélectionner automatiquement le coup.

Le guide Google Docs reste la source écrite primaire : https://docs.google.com/document/d/1wLCj8IeMRzZhb9db1klvD1Y3hMKa_Pb4f2siD83GnKc/edit  
Le code communautaire est une source secondaire exécutable : https://github.com/SynchEleven/rnb-calc-ultimate/blob/main/calc/src/ai.ts

## 2. Moteur de score et dégâts

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Comparaison des dégâts | Les dégâts de chaque attaque sont convertis en distributions ; les combinaisons possibles de rolls sont parcourues pour identifier le maximum. | Les dégâts sont plafonnés aux PV actuels du défenseur pour la comparaison. | 596–647 |
| Attaque la plus puissante | Le coup ayant le maximum reçoit le marqueur HD (« highest damage »), puis la distribution de score est enrichie par la variance. | En cas d'égalité au maximum, les candidats ex æquo peuvent tous recevoir le marqueur HD. | 640–707 |
| K.-O. | Bonus de +6 si l'IA agit avant la cible ou utilise une priorité positive ; sinon +3. | La vitesse est testée avec `spe >=` : une égalité est donc traitée comme « IA plus rapide ». | 626–630 |
| Talent de snowball sur K.-O. | +1 supplémentaire avec Moxie, Beast Boost, Chilling Neigh ou Grim Neigh. | S'ajoute au bonus de K.-O. | 632–638 |
| Attaques exclues du calcul HD / K.-O. | Les attaques de statut et certaines attaques nommées sont exclues du calcul du maximum ; certaines attaques différées ou piégeantes conservent toutefois un bonus de K.-O. | Explosion, Final Gambit, Rollout, Misty Explosion et Self-Destruct sont ignorées dans cette branche de K.-O. ; Relic Song, Meteor Beam, Future Sight et les attaques piégeantes suivent une exception. | 650–669 |
| Critique élevé | Une attaque à taux de critique élevé et super efficace peut recevoir +1. | 50 % dans le code. | 742–777 |
| Distribution finale | Les états de scores possibles sont pondérés, puis le meilleur score de chaque état partage la probabilité de cet état entre les coups ex æquo. | Ce n'est pas un argmax global déterministe ; le résultat est une distribution de choix. | 2580–2618 |

**Valeurs de référence du guide à préserver séparément :** attaque avec dégâts maximaux +6 (80 %) / +8 (20 %) ; K.-O. lent +9 (80 %) / +11 (20 %) ; K.-O. rapide +12 (80 %) / +14 (20 %). Le code ci-dessus construit une distribution de scores par étapes et ne doit pas être présenté comme une transcription littérale de ces trois lignes du guide. Il faut rapprocher les deux modèles avant toute reproduction exacte.

## 3. Priorité, contrôle de vitesse et dégâts conditionnels

| Famille | Règle observée | Conditions / réserves | Code |
|---|---|---|---|
| Priorité de secours | +11 à une attaque prioritaire si l'IA est plus lente et est menacée de K.-O. | Inclut Grassy Glide sous terrain Herbe ; exige des dégâts valides. | 963–973 |
| Terrain Psy | -40 aux attaques de priorité positive. | Le contrôle vise les attaques dont la priorité native est positive. | 975–980 |
| Piégeage offensif | +6, avec un bonus additionnel +2 à 20 % (donc +8 dans cette branche). | Dégâts valides requis. | 982–994 |
| Réduction de Vitesse avec dégâts | +6 si l'effet de baisse est exploitable ; sinon +5. | Vérifie notamment vitesse relative et talents Contrario, Corps Sain, Écran Fumée. Si le coup a déjà un score HD non nul, cette règle ne s'applique pas. | 996–1019 |
| Baisse offensive garantie | +6 pour Skitter Smack, Trop Kick, Snarl, Mystical Fire et Breaking Swipe lorsque le coup n'est pas déjà HD. | +6 si baisse applicable et cible ayant des attaques de catégorie correspondante ; sinon +5. Le code signale un TODO doubles. | 1021–1047 |
| Acid Spray | +6. | Bonus additif, annoncé comme cumulable avec les bonus de K.-O. | 1049–1055 |
| Future Sight | +8 si l'IA est plus rapide et menacée ; +6 sinon. | Branche spéciale ; à valider avec la mécanique de délai et l'ordre réel des tours. | 1057–1060 et suite de la branche |

## 4. Pièges, protections et utilitaires

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Pièges de Roc | -40 si déjà présents ; sinon +8 au premier tour de sortie, +6 ensuite, avec +1 à 75 %. | Le bonus de premier tour et la branche probabiliste sont distincts. | 1168–1191 |
| Picots / Pics Toxik | -40 si le nombre maximal de couches est atteint ; sinon +8 au premier tour ou +6 ensuite, puis +1 à 75 %. | -1 additionnel si le même danger est déjà posé du côté joueur. | 1193–1229 |
| Toile Gluante | +9 au premier tour de sortie, +6 ensuite, plus +3 à 75 %. | Le code ne montre pas ici de vérification d'immunité ou de valeur réelle des entrants. | 1231–1247 |
| Protection (Protect, King's Shield, Spiky Shield, Baneful Bunker, Detect) | Base +6. | -20 si protection utilisée les deux tours précédents ou si les dégâts secondaires mettent K.-O. ; -2 si incitation négative / statut brûlure-poison sur l'IA ; +1 si incitation positive / cible brûlée ou empoisonnée ; -1 au premier tour de sortie. | 1249–1304 |
| Protection répétée | Une pénalité -20 à 50 % est ajoutée si la protection a été utilisée au tour précédent. | Se cumule avec le modèle de score précédent. | 1295–1303 |
| Imprison | +9 si au moins une attaque est commune avec l'adversaire ; -20 sinon ou si l'adversaire est déjà emprisonné. | Dépend de la liste de mouvements connue par le calculateur. | 1309–1325 |
| Baton Pass | -20 si dernier Pokémon ; +14 si substitut ou statistiques augmentées ; 0 sinon. | La branche neutre à 0 évite le score générique +6. | 1327–1345 |
| Vent Arrière | +9 si l'IA est plus lente et que Vent Arrière n'est pas actif ; +5 si elle est déjà plus rapide ; -40 si déjà actif. | TODO de mise à jour doubles. | 1347–1366 |
| Distorsion | -20 si déjà active ; sinon +10 si l'IA est plus lente, +5 si elle est plus rapide. | TODO doubles. | 1368–1388 |
| Bluff | +9 au premier tour de sortie si la cible n'a ni Attention ni Envelocape ; -40 sinon. | La branche est fortement dépendante de l'état « premier tour ». | 1390–1400 |
| Helping Hand / Follow Me | -6. | Commentaire explicite : valeurs neutralisées car le calculateur n'a pas de prise en charge doubles à cet endroit. Ne pas interpréter comme leur vraie valeur tactique en doubles. | 1402–1410 |

## 5. Sommeil, soin, Encore et actions de soutien

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Sommeil | La branche n'ajoute le bonus conditionnel que si l'IA ne voit pas de K.-O. ; score de sommeil initial +1, avec +1 supplémentaire si Dream Eater / Nightmare est disponible et que la cible n'a ni Snore ni Sleep Talk ; +1 si Hex est présent. | Branche probabiliste à 25 %. TODO doubles. | 1780–1807 |
| Soin solaire | À 100 % PV : -20 ; à partir de 85 % : -6 ; sinon, le calcul tente de tenir compte du soleil. | Le code passe provisoirement un taux de soin de 1 sous soleil et marque explicitement un TODO. | 2174–2204 |
| Soin normal | À 100 % PV : -20 ; à partir de 85 % : -6 ; sinon, +5 puis +2 à une probabilité dépendant de `shouldAIRecover`. | Taux de soin nominal 50 %. La probabilité dépend de PV, dégâts adverses estimés, ordre de jeu et statut Toxic. | 2206–2237 |
| Rest | Base +5 ; +2 selon `shouldAIRecover` ; +1 supplémentaire selon synergie (Baie Prine / Baie Maron, Sleep Talk / Snore, Mue, Matinal ou Hydratation sous pluie). | Les probabilités sont modulées par la probabilité de soin. | 2239–2263 |
| Provoc | -40 si la cible est déjà provoquée ; sinon +9 si elle menace Distorsion non active ou Defog dans la condition prévue, +5 autrement. | La condition Defog dépend aussi d'un état de terrain et de vitesse. | 2265–2285 |
| Encore | -40 au premier tour de sortie de la cible ; +7 si l'IA est plus rapide et l'incitation Encore est présente ; si l'IA est plus lente, +5 avec +1 à 50 %. | **Réserve majeure :** le commentaire du code dit que le guide ne précise pas le cas « plus rapide sans incitation » ; le contributeur suppose +6, mais la branche visible ne l'ajoute pas explicitement. Ne pas figer cette hypothèse comme règle officielle. | 2287–2323 |
| Coaching | -20. | TODO explicite doubles ; le guide décrit des bonus positifs dans certains cas doubles. Divergence connue, pas une règle à reproduire. | 2109–2120 |

## 6. Défauts, limites et décisions d'implémentation

1. **Ne pas copier les bugs du calculateur.** Les TODO multi-hit, critiques, dégâts valides, doubles, Coaching et soin solaire sont des lacunes reconnues par le code ou son README.
2. **Ne pas transformer les scores en probabilités directement.** Les probabilités interviennent dans les états de score, puis la sélection se fait entre les scores maximaux de chaque état.
3. **Ne pas confondre la règle du guide avec le code communautaire.** Les valeurs de scoring de référence du guide et les branches de la réimplémentation doivent rester deux colonnes de preuve.
4. **Ne pas transposer la connaissance cachée de Run & Bun.** Pour Sunset Arise, les entrées du scoring sont limitées aux informations visibles/révélées et aux champs explicitement autorisés par un événement/scénario, conformément à P1-11-A/B.
5. **Ne pas figer les exceptions Gen 8 dans un moteur Gen 9.** Recalculer dégâts, priorités, immunités, talents, objets, météo, terrains et cibles à partir des règles de Sunset Arise.

## 7. Conséquences pour les deux profils demandés

Les deux profils doivent partager le même moteur légal, le même état de combat et les mêmes règles de connaissance. Seule la profondeur/complétude de l'évaluation varie.

### Profil 1 — tactique allégée, inspirée de Run & Bun

- Utiliser le classement des dégâts et les K.-O. avec vitesse/priorité.
- Évaluer les attaques de statut et de contrôle simples seulement lorsque leur effet est immédiatement pertinent.
- Éviter les chaînes de synergies avancées et les branches probabilistes secondaires.
- Garder une part de choix parmi les meilleurs coups pour éviter une séquence mécanique ; le taux exact reste à calibrer.
- Ne jamais choisir une action illégale ni utiliser d'information cachée.

### Profil 2 — fidélité comportementale Run & Bun 1.07

- Reproduire le modèle de score par action/cible, les bonus conditionnels, les distributions et le partage des probabilités entre meilleurs scores.
- Implémenter les familles documentées une par une, avec tests de référence et cas limites.
- Utiliser le guide Croven comme autorité pour le comportement original, le code communautaire comme carte de branches et source de cas à auditer.
- Corriger les défauts de la réimplémentation plutôt que les reproduire ; toute divergence assumée doit être documentée.
- Adapter toutes les décisions au moteur Gen 9 et aux règles de Sunset Arise.
- Respecter strictement P1-11-A/B : aucun scouting implicite et aucune lecture de l'équipe non révélée.

**Paramètres encore ouverts :** taux de variance exact du profil 1 ; stratégie de départage ; couverture initiale des familles tactiques ; politique de switch volontaire ; comportement doubles ; définition du degré de fidélité lorsque le guide est silencieux. Ces points doivent être arbitrés avant l'implémentation, pas inventés dans ce dossier.

## 8. Prochaines preuves nécessaires

- Comparer les tableaux exacts du guide Croven à chaque famille de score, et non seulement à la réimplémentation.
- Vérifier séparément la feuille Google Sheets de sélection post-K.-O.
- Construire des fixtures chiffrées pour chaque seuil de soin (40/50/66/70/85/100 %), vitesse, priorité, K.-O., égalité de score et statut.
- Tester les attaques multi-coups, coups critiques, immunités et rolls de dégâts nuls.
- Définir les règles doubles uniquement après validation de B1 et des scénarios doubles.
- Aucun benchmark ni test pratique n'est revendiqué par cette matrice.

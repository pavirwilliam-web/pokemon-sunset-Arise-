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
- Construire des fixtures chiffrées pour les scores post-K.-O. (+5 à −1), les deux exceptions, les égalités de score et l'ordre d'équipe.
- Construire des fixtures chiffrées pour chaque seuil de soin (40/50/66/70/85/100 %), vitesse, priorité, K.-O., égalité de score et statut.
- Tester les attaques multi-coups, coups critiques, immunités et rolls de dégâts nuls.
- Définir les règles doubles uniquement après validation de B1 et des scénarios doubles.
- Aucun benchmark ni test pratique n'est revendiqué par cette matrice.


## 9. Configuration, écrans, statuts et échanges d'objets

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Terrain | +8 ; +9 avec Terrain Extender ; -40 si un terrain est déjà actif. | Le code teste l'existence d'un terrain actif globalement. | 1475–1498 |
| Mur Lumière / Protection | Base +6 ; +1 avec Light Clay et +1 à 50 % si l'adversaire possède une attaque correspondante. | La branche n'ajoute pas le bonus de pertinence si aucune attaque correspondante n'est connue. | 1500–1534 |
| Clonage | Base +6 ; +2 si la cible dort ; +2 si l'IA est plus rapide et la cible est vampigraine ; -8 si l'adversaire a une attaque sonore. | Refus -40 si Infiltration adverse, PV IA <=50 %, ou clone déjà présent ; ajoute aussi -1 à 50 %. | 1536–1567 |
| Explosion / Destruction / Brume Explosive | -40 si aucun dégât valide ou si l'IA sacrifie son dernier Pokémon alors que le joueur en a encore ; sinon +10 sous 10 % PV, +8 à 70 % sous 33 %, +7 à 50 % sous 66 %, +7 à 5 % au-dessus. | Si les deux camps sont au dernier Pokémon, ajoute -1. La branche est spécifique au sacrifice et doit être testée dans les règles de combat réelles. | 1569–1613 |
| Souvenir | -40 si dernier Pokémon ; +16 sous 10 % PV ; sinon base +6 et bonus +8 à 70 % sous 33 %, +7 à 50 % sous 66 %, +7 à 5 % au-dessus. | Le score tient compte des PV de l'utilisateur, pas uniquement de la cible. | 1615–1657 |
| Paralysie | Refus -40 si cible déjà affectée, immunité électrique pertinente ou talent Limber ; sinon +8 si la paralysie rend l'IA plus rapide / active Hex / exploite confusion ou attraction, +7 autrement ; -1 à 50 %. | Thunder Wave, Stun Spore, Nuzzle, Glare. Les immunités sont à recalculer en Gen 9. | 1659–1693 |
| Feu Follet | Refus -20 si cible déjà sous statut ou de type Feu ; sinon +6, puis bonus de 0 à +2 à 37 % selon présence de Hex et d'une attaque physique chez l'adversaire. | La condition de type Feu et le taux 37 % sont à confirmer avec le guide primaire. | 1695–1725 |
| Tourmagik / Passe-Passe | +6 et +1 à 50 % avec Orbe Toxique, Orbe Flamme ou Boue Noire ; +7 avec Balle Fer, Queue de Fer ou Piquants ; +5 autrement. | Le code ne vérifie pas dans cette branche toute la valeur de l'objet reçu par l'adversaire : réserve de fidélité importante. | 1727–1753 |
| Sommeil infligé | -20 si immunité de sommeil (Insomnia, Vital Spirit, Sweet Veil), statut déjà présent, terrain Électrik ou Brumeux ; sinon base +6. | Yawn, Dark Void, Grass Whistle, Sing, Hypnosis. La suite de la branche ajoute des incitations probabilistes. | 1755–1778 |
| Poison / Toxic | Base +6 ; à 38 %, bonus conditionnel jusqu'à +2 si cible au-dessus de 20 % PV, non mise K.-O. et synergie Hex / Venom Drench / Merciless. | Refus -40 si cible déjà affectée ou immunisée Poison/Acier sans Corrosion. | 1815–1845 |

## 10. Placement, boosts et préparation offensive

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Configuration générale | Certaines attaques de setup reçoivent -40 si l'IA est menacée de K.-O. ; Unaware adverse bloque une partie des boosts. | Exception dans la liste pour Power-Up Punch, Swords Dance et Howl. | 1847–1872 |
| Setup offensif | Base +6 ; +3 si l'adversaire est incapable d'agir ; -5 si l'IA est plus lente et se fait mettre K.-O. en deux coups. | Le code contient des blocs commentés « Run and bug » pour certains ajustements ; ils ne sont donc pas actifs. | 1905–1934 |
| Setup défensif | Base +6, avec -5 si l'IA est plus lente et se fait mettre K.-O. en deux coups ; branche secondaire à 95 % ajoute jusqu'à +2 si adversaire incapable d'agir et/ou boosts Défense/Déf. Spé. utiles. | Le commentaire précise que ce bloc peut nécessiter une mise à jour et repose partiellement sur la mémoire du contributeur. | 1936–1967 |
| Agilité / Poliroche / Allègement | +7 si l'IA est plus lente ; -20 si elle est déjà plus rapide. | Pas de contrôle plus fin de l'utilité réelle du gain de vitesse dans la branche. | 1969–1985 |
| Plénitude offensive Tail Glow / Machination / Gonflette | Base +6 ; +3 si cible incapable d'agir ; sinon +1 si l'IA n'est pas mise K.-O. en trois coups, +1 supplémentaire si plus rapide ; -5 si plus lente et mise K.-O. en deux coups ; -1 si Att. Spé. déjà >= +2. | Branche spécifique, distincte du setup générique. | 1987–2015 |
| Exuviation | Base +6 ; +3 si cible incapable d'agir ; +2 si l'IA peut survivre à la réponse après Exuviation, sinon -2 ; -20 si les boosts sont déjà jugés inutiles. | Vérification de survie dépendante des dégâts calculés. | 2017–2042 |
| Cognobidon | -40 si Attaque déjà maxée ou si le coût de PV tue l'utilisateur ; +9 si cible incapable d'agir ; +8 si l'IA survit après le coût ; +4 sinon. | La Baie Sitrus est incluse dans le calcul des PV après Cognobidon. | 2044–2066 |
| Énergie / Laser Focus | +7 si Super Luck, Sniper, Scope Lens ou attaque à haut taux de critique ; +6 autrement. | Refus -40 si Focus Energy déjà actif, cible Battle Armor / Shell Armor ou IA menacée de K.-O. | 2068–2095 |
| Coaching | -20 dans ce calculateur. | TODO doubles ; connu comme écart avec le guide et ne doit pas être reproduit comme comportement fidèle. | 2109–2120 |
| Lame de Roc / attaques à setup différé | Meteor Beam : +9 avec Power Herb, -20 sinon. | Les autres branches spéciales sont indexées dans le dossier de reconstruction et restent à comparer au guide. | 2122–2140 |

## 11. Contre-attaques, assurance et interactions spéciales

| Famille | Règle observée | Conditions / probabilités | Code |
|---|---|---|---|
| Lien du Destin | Si l'IA est plus rapide et menacée : +6 et +1 à 81 % ; si plus lente : +5 et +1 à 50 %. | La lecture littérale des valeurs de `rate` doit être interprétée avec `updateMoveKVPWithMoveStrings`, pas comme une probabilité directe de sélection. | 2130–2158 |
| Riposte / Voile Miroir | -20 si IA menacée de K.-O., si immunité de type, absence de move adverse correspondant, ou absence de Fermeté / Ceinture Force à PV max. | Sinon base +6 ; +2 si l'adversaire ne dispose que de la catégorie correspondante et peut K.-O. l'IA ; bonus +2 à 80 % dans le cas prévu ; pénalités -1 à 25 % si l'IA est plus rapide ou si la cible a une attaque de statut. | 2322–2377 |
| Lévikinésie | -40 si déjà active ; +8 si l'IA est plus rapide et l'adversaire possède une attaque Sol infligeant des dégâts ; +5 autrement. | La présence d'une attaque Sol est déterminée à partir des mouvements adverses connus par le calculateur. Pour Sunset Arise, seules les attaques révélées doivent être utilisées. | 2379–2408 |
| Sommeil Talk | -40 si l'IA n'est pas endormie. | Les autres restrictions d'éligibilité doivent être garanties par le moteur de combat, pas seulement par le score. | 2420–2426 |
| Boutefeu / Flame Charge | +6 si non HD, IA plus lente et dégâts valides. | Le commentaire source dit explicitement que cette règle est une supposition du contributeur, pas une règle confirmée du guide. | 2428–2435 |
| Poudre | -50 contre type Plante, talent Overcoat ou Safety Goggles. | À recalculer avec les immunités et objets Gen 9. | 2437–2446 |
| Statut déjà présent | -40 pour les attaques de statut listées dans `statusApplyingMoves` si la cible a déjà un statut. | Le commentaire README signale que la liste `statusApplyingMoves` est incomplète. | 2448–2454 |
| Vampigraine | -20 contre type Plante. | La légalité et l'efficacité doivent être calculées par le moteur Gen 9. | 2456–2462 |
| Première Impression | -50 si ce n'est pas le premier tour de sortie. | La légalité doit aussi être vérifiée par le moteur. | 2464–2470 |
| Anti-Air / Mille Flèches | +6 si la cible peut être mise au sol (Vol ou Lévitation). | Règle attribuée par le commentaire à Grintoul et Berry ; à confirmer avec le guide primaire. | 2472–2478 |
| Météo déjà active | -40 si Danse Pluie / Zénith / Tempête de Sable / Grêle correspond à la météo déjà active. | Ne pas transposer « Hail » sans vérifier l'équivalent Gen 9 (neige/grêle selon le jeu). | 2480–2490 |

## 12. Limite de périmètre : changements de Pokémon

Cette matrice décrit les branches de notation des attaques dans `generateMoveDist()`. Elle **ne constitue pas** une matrice de sélection des changements de Pokémon. Le code de switch-in, les scores d'entrée, les pivots, les retraits forcés et les tie-breaks doivent être audités séparément dans les fonctions dédiées, puis comparés à la feuille Google Sheets post-K.-O. référencée dans le dossier principal.

En conséquence, aucun score de switch-in ni aucune politique de changement volontaire n'est affirmé ici. Pour Sunset Arise, le calcul des changements devra respecter les informations réellement révélées : pas de connaissance de l'équipe complète cachée du joueur.

## 13. Revue des preuves et suite immédiate

- Les lignes ci-dessus sont des **observations du code communautaire** ; elles ne deviennent pas automatiquement des règles officielles Run & Bun.
- Plusieurs commentaires sont explicitement des suppositions, souvenirs ou TODO du contributeur (Encore, Flame Charge, certains setup défensifs, Coaching, soin solaire, doubles).
- Le scoring post-K.-O. est maintenant transcrit depuis la feuille originale ; la politique de switch volontaire demeure une branche distincte à auditer et à tester.
- Le code communautaire possède des dépendances et hypothèses de format qui ne sont pas équivalentes à Sunset Arise Gen 9.
- Aucun test pratique, benchmark ni validation dans le jeu n'est revendiqué par cet ajout.


### 12.1 Résultat de l'audit du dépôt sur le switch post-K.-O.

L'audit du dépôt communautaire confirme que son README classe explicitement **Post-KO switch-in AI** et **Switch percentage** parmi les éléments non terminés. La recherche dans `calc/src/ai.ts` n'a pas identifié de moteur complet de sélection du remplaçant ; ce fichier décrit principalement la distribution de choix d'attaques. La feuille de calcul originale est donc une preuve distincte et nécessaire.

### 12.2 Règle post-K.-O. retrouvée dans la feuille originale

**Source primaire distincte :** [Post-KO Switch-in AI — Google Sheets](https://docs.google.com/spreadsheets/d/12lf3HKbiAaMdpIK6caS2n3mA0CE4RJtOfMtpy7zpHgc/edit), onglet/document intitulé « Post-KO Switch-in AI ». Le contenu des cellules est également reproduit dans le miroir [PokemonRunAndBunHelper — Post-KO Switch-in AI.txt](https://github.com/pranavmenonx/PokemonRunAndBunHelper/blob/main/Post-KO%20Switch-in%20AI.txt) et dans [Seatgem — Post-KO Switch-in AI](https://seatgem.com/2023/03/pokemon-run-bun-post-ko-switch-in-ai.html).

La feuille indique que, lorsqu'un Pokémon de l'IA doit entrer (après un K.-O. ou situation similaire), l'IA calcule le score de chacun de ses Pokémon éligibles face au Pokémon du joueur actuellement actif. Elle choisit le score maximal ; en cas d'égalité, elle prend le premier Pokémon dans l'ordre de l'équipe.

| Score | Condition de la feuille | Lecture opérationnelle |
|---:|---|---|
| +5 | Le Pokémon IA est plus rapide et met le Pokémon joueur K.-O. en un coup. | Priorité maximale à une entrée capable d'éliminer immédiatement tout en agissant avant. |
| +4 | Le Pokémon IA est plus lent, met K.-O. en un coup et ne se fait pas lui-même mettre K.-O. en un coup. | Entrée létale mais plus lente, à condition de survivre au coup adverse. |
| +3 | Le Pokémon IA est plus rapide et inflige davantage de dégâts qu'il n'en reçoit ; les dégâts sont comparés en pourcentage, pas en valeurs brutes. | Avantage d'échange favorable avec vitesse. |
| +2 | Le Pokémon IA est plus lent et inflige davantage de dégâts qu'il n'en reçoit ; comparaison en pourcentage. | Avantage d'échange favorable sans avantage de vitesse. |
| +1 | Le Pokémon IA est plus rapide. | Avantage de vitesse sans condition supérieure validée. |
| 0 | Cas par défaut. | Aucun des cas précédents n'est satisfait. |
| −1 | Le Pokémon IA est plus lent et se fait mettre K.-O. en un coup. | Entrée défavorable. |

**Cas particuliers explicitement listés :** Métamorph (Ditto) reçoit +2 ; Qulbutoké et Wynaut reçoivent +2 tant qu'ils ne sont pas plus lents que le Pokémon joueur et ne sont pas mis K.-O. en un coup.

**Portée et réserves :** la feuille documente le classement des remplaçants après K.-O. ; elle ne décrit pas à elle seule toutes les conditions d'éligibilité du moteur de combat (Pokémon déjà K.-O., choix forcés, effets de pivot, etc.). Les calculs de dégâts, les PV courants, les priorités, les égalités de vitesse et les interactions Gen 9 doivent être définis/testés côté Sunset Arise. La comparaison en pourcentage est explicitement confirmée pour les cas +3/+2, mais la feuille ne détaille pas ici les formules de dégâts ou les règles d'arrondi.

### 12.3 Ne pas confondre le switch post-K.-O. et le switch volontaire

La feuille post-K.-O. ne doit pas être utilisée comme preuve suffisante du switch volontaire en plein tour. Le guide Croven décrit séparément un switch volontaire rare, en combats simples uniquement (en doubles, pas de switch ordinaire, sauf situations de niche comme Requiem) : (1) le Pokémon actif de l'IA ne doit avoir que des coups inefficaces, score ≤ −5 ; (2) il doit exister au moins un remplaçant plus rapide que le Pokémon joueur et qui ne se fait pas OHKO, OU plus lent et qui ne se fait pas 2HKO ; (3) le Pokémon actif de l'IA ne doit pas être sous 50 % de PV (donc 50 % exactement satisfait le seuil tel qu'écrit). Si ces conditions sont réunies, l'IA a 50 % de chances de switcher. Le remplaçant est choisi avec le scoring post-K.-O., mais les candidats qui échouent au filtre vitesse/survie du point (2) sont exclus.

**Bug documenté :** le code de référence traite incorrectement le filtre (2) : après avoir trouvé un remplaçant plus rapide, il peut considérer à tort que tous les remplaçants suivants sont également plus rapides. Le guide signale ce défaut ; Sunset Arise doit évaluer chaque candidat indépendamment. Le guide ne fournit pas dans ce résumé de précision sur le traitement des égalités de vitesse dans ce filtre volontaire ; ne pas assimiler automatiquement cette condition au test de vitesse du scoring post-K.-O. Cette politique doit rester distincte et être testée séparément.

Conséquences pour Sunset Arise :
- le profil fidèle peut désormais reproduire le classement post-K.-O. documenté, sous réserve d'adaptation Gen 9 et de tests ;
- il faut implémenter deux fonctions séparées : `scorePostKOSwitchIn()` et `shouldVoluntarySwitch()` ;
- le tie-break post-K.-O. est le premier Pokémon dans l'ordre de l'équipe, pas un tirage aléatoire ;
- aucun des deux profils ne doit consulter l'équipe cachée du joueur : seuls le Pokémon adverse actif et les éléments effectivement révélés entrent dans les calculs ;
- les règles de switch volontaire restent à confronter au guide et ne doivent pas être déduites de la feuille post-K.-O.

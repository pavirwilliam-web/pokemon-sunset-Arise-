# Référence fonctionnelle — mécaniques de combat Gen 9

Date : 20 décembre 2026

## 1. Décision de référence

Pokémon Sunset Arise prend la **neuvième génération (Pokémon Écarlate et Violet)** comme référence fonctionnelle de son système de combat. Pokémon Noir et Blanc reste une référence historique et un point de comparaison, mais ne détermine pas les règles actives lorsqu'elles ont évolué.

Cette référence concerne les combats principaux Pokémon, pas les règles d'un format compétitif particulier. Les règles de format (solo, duo, restrictions d'équipe, niveau normalisé, etc.) sont des paramètres distincts à définir pour les rencontres de Sunset Arise.

Ce document est une spécification de référence et une carte des systèmes à implémenter. Il ne signifie pas que le moteur de combat existe déjà.

## 2. Structure d'un tour

Le moteur doit gérer un tour comme une séquence de phases déterministes, avec des événements déclenchés par les capacités, objets et effets :

1. choix des actions par les participants ;
2. détermination de l'ordre d'action, en tenant compte de la priorité, de la Vitesse et des modificateurs ;
3. vérification des conditions qui empêchent ou modifient l'action (statut, apeurement, immobilisation, Provoc et autres effets) ;
4. exécution de l'attaque et résolution de ses impacts ;
5. déclenchement des effets après l'attaque, des capacités et des objets ;
6. résolution des effets de fin de tour (statuts, météo, terrains, effets temporaires et objets) ;
7. vérification des K.-O., changements de Pokémon et fin du combat.

L'ordre exact de certains événements dépend des effets impliqués. Il faudra donc un système d'événements/ordre de résolution, et non une simple liste rigide d'instructions.

## 3. Calcul des dégâts

Le calcul moderne doit prendre en compte au minimum :

- niveau du Pokémon attaquant ;
- puissance effective de l'attaque, y compris les puissances conditionnelles ;
- statistique offensive pertinente (Attaque ou Attaque Spéciale) ;
- statistique défensive pertinente (Défense ou Défense Spéciale) ;
- modifications de statistiques et effets qui les ignorent ;
- classe physique/spéciale/statut de l'attaque ;
- STAB (bonus d'attaque du même type) ;
- efficacité du type contre chacun des types de la cible ;
- coups critiques et variation aléatoire ;
- météo, terrain, écrans, capacités, objets et effets particuliers ;
- effets propres à l'attaque : dégâts fixes, nombre de coups, recul, drain, dégâts indirects, etc.

Le calcul doit respecter les arrondis et l'ordre des modificateurs propres à Gen 9. Il ne faut pas appliquer une formule simplifiée puis multiplier tous les bonus dans un ordre arbitraire : plusieurs effets ont des règles d'arrondi et des priorités de calcul précises.

Repères Gen 9 :
- un coup critique standard utilise le multiplicateur moderne de 1,5 ; ne pas reprendre le multiplicateur de 2 de Gen 5 ;
- le facteur aléatoire ordinaire des dégâts correspond à un tirage entre 85 et 100 % ;
- le STAB standard est de 1,5, avec adaptations selon les capacités et la Téracristallisation ;
- les attaques physiques utilisent Attaque contre Défense ; les attaques spéciales utilisent Attaque Spéciale contre Défense Spéciale, indépendamment du type élémentaire de l'attaque.

Les attaques à dégâts fixes, à dégâts calculés par niveau, à puissance variable, à coups multiples ou avec des règles spéciales doivent avoir des traitements dédiés.

## 3 bis. Formule et ordre des calculs — précision Gen 9

Le calculateur Smogon consulté implémente une chaîne de calcul Gen 7/8/9 commune, avec les adaptations propres à chaque génération. Pour Sunset Arise, la cible est la branche Gen 9. La formule de base standard peut être représentée ainsi (hors attaques à dégâts spéciaux) :

\[
D_{base}=\left\lfloor\frac{\left\lfloor\left(\left\lfloor\frac{2L}{5}\right\rfloor+2\right)\times P\times A}{D}\right\rfloor}{50}\right\rfloor+2
\]

où \(L\) est le niveau, \(P\) la puissance effective, \(A\) la statistique offensive retenue et \(D\) la statistique défensive retenue. Cette écriture est une présentation mathématique ; l'implémentation doit respecter les troncatures et arrondis intermédiaires du moteur de référence, et non calculer toute l'expression en virgule flottante puis arrondir une seule fois.

### Sélection des statistiques

- Attaque physique ordinaire : Attaque de l'attaquant contre Défense de la cible.
- Attaque spéciale ordinaire : Attaque Spéciale contre Défense Spéciale.
- Certaines attaques imposent une statistique particulière ou utilisent les statistiques de l'adversaire (ex. Body Press, Foul Play).
- Les rangs négatifs/positifs sont appliqués selon les règles critiques et les capacités qui ignorent les rangs.
- Des capacités, objets, météo et effets de terrain peuvent modifier la statistique effective avant le calcul.

### Ordre de calcul de référence

Pour une attaque ordinaire, le pipeline doit respecter les grandes phases suivantes :

1. déterminer le type, la cible, la puissance effective et la classe réelle de l'attaque (certaines attaques changent de type, de puissance ou de catégorie selon le contexte) ;
2. calculer les statistiques offensives et défensives effectives, en tenant compte des rangs, capacités, objets et effets de champ ;
3. calculer les dégâts de base ;
4. appliquer les modificateurs qui interviennent dans cette phase, notamment certaines conditions météorologiques et le multiplicateur de coup critique (1,5 en Gen 9) ;
5. appliquer le facteur aléatoire : 16 résultats possibles, correspondant à 85 %, 86 %, …, 100 % ;
6. appliquer le STAB, y compris les adaptations de capacité et de Téracristallisation ;
7. appliquer l'efficacité des types et les arrondis correspondants ;
8. appliquer les modificateurs restants (brûlure lorsque ses conditions sont réunies, écrans, capacités, objets, protections et autres effets) avec leurs règles d'arrondi propres ;
9. garantir le minimum de dégâts applicable aux attaques qui infligent des dégâts, puis limiter les dégâts aux PV restants de la cible.

Cet ordre est important : déplacer le facteur aléatoire, le STAB, l'efficacité des types ou les modificateurs finaux peut changer le résultat d'un point de dégât, voire davantage lorsque plusieurs effets se combinent. Les modificateurs ne doivent donc pas être regroupés dans un unique multiplicateur flottant.

### Repères numériques vérifiés dans le code de référence

- Coup critique standard : multiplicateur ×1,5 en Gen 9 ; certains effets peuvent modifier ce multiplicateur ou empêcher un critique.
- Facteur aléatoire standard : 85 à 100 %, avec 16 résultats entiers possibles.
- STAB standard : ×1,5 lorsqu'une attaque partage un type avec le Pokémon ; les capacités comme Adaptability et les règles Téracristal modifient ce calcul.
- Météo : le soleil renforce les attaques Feu et affaiblit les attaques Eau ; la pluie renforce Eau et affaiblit Feu. Les attaques et capacités spéciales peuvent prévoir des exceptions.
- Neige : renforce la Défense des Pokémon de type Glace contre les attaques physiques ; la tempête de sable renforce la Défense Spéciale des Pokémon Roche contre les attaques spéciales.
- Écrans : Protection, Mur Lumière et Voile Aurore modifient les dégâts selon le type d'attaque et le format du combat ; le calcul n'est pas identique en solo et en duo.
- Brûlure : réduit normalement de moitié les dégâts physiques de la cible brûlée, sous réserve des exceptions d'attaque/capacité.
- Efficacité : le multiplicateur résulte des interactions avec chacun des types de la cible ; les immunités, capacités et effets spéciaux peuvent le modifier.

### Cas qui exigent une branche de calcul dédiée

Les attaques à dégâts fixes, dégâts dépendant du niveau ou des PV, puissance variable, coups multiples, attaques en plusieurs tours, attaques qui choisissent une statistique ou une catégorie, et attaques dont le type change en fonction d'un objet, d'une capacité, de la météo ou du terrain ne doivent pas passer aveuglément par la formule ordinaire. Elles doivent être identifiées et traitées par des règles dédiées.

## 4. Statistiques et changements de rang

Les six statistiques principales sont PV, Attaque, Défense, Attaque Spéciale, Défense Spéciale et Vitesse. Précision et esquive peuvent aussi être modifiées en combat.

Les changements de rangs suivent l'échelle de combat standard, de -6 à +6. Ils peuvent être causés par les attaques, capacités et objets. Les rangs sont généralement réinitialisés lorsque le Pokémon quitte le terrain, sauf effets explicitement conçus pour persister.

Le moteur doit distinguer :
- la statistique de base ;
- la statistique calculée selon niveau, IV, EV et nature ;
- la statistique effective après rangs et modificateurs temporaires ;
- les effets qui ignorent, inversent, copient, bloquent ou réinitialisent certains changements.

Les baisses de statistiques ne sont pas toujours appliquées : capacités, objets, talents de terrain ou effets de protection peuvent les empêcher ou les inverser.

## 5. Ordre d'action et priorité

La priorité d'une attaque est résolue avant la comparaison de Vitesse. À priorité égale, la Vitesse effective détermine normalement l'ordre, avec prise en compte des effets de capacités, objets, météo, paralysie et autres modificateurs. Les égalités sont départagées selon les règles du moteur.

Le système doit donc prendre en charge :
- les valeurs de priorité des attaques ;
- les effets qui augmentent ou diminuent la priorité ;
- les effets qui modifient la Vitesse ;
- les effets qui inversent l'ordre lié à la Vitesse, comme Distorsion ;
- les changements de priorité et interruptions propres à certaines capacités/attaques.

## 6. Statuts et états temporaires

Le moteur doit distinguer deux familles :

- **Statuts non volatils** : brûlure, paralysie, sommeil, gel, poison et empoisonnement grave. Un Pokémon ne peut normalement en avoir qu'un seul à la fois. Ils persistent lorsqu'il quitte le terrain et reviennent avec lui, jusqu'à guérison.
- **États volatils** : confusion, apeurement, attraction, piège, recharge, entrave, verrouillage sur une attaque et autres effets temporaires. Plusieurs peuvent coexister. La plupart sont supprimés lorsque le Pokémon quitte le terrain ; chaque effet doit toutefois définir ses règles propres.

Les règles ci-dessous sont celles des combats principaux de la génération 9, et non celles de Pokémon Champions ou de Légendes Pokémon : Z-A. Le code Gen 9 de Pokémon Showdown consulté confirme notamment les valeurs de dégâts résiduels, le ralentissement de paralysie, les durées de sommeil/confusion et les tests de dégel.

### 6.1 Statuts non volatils

| Statut | Effet principal Gen 9 | Résolution |
|---|---|---|
| Brûlure | Retire normalement 1/16 des PV max à la fin du tour et réduit de moitié les dégâts des attaques physiques du Pokémon brûlé. | Dégâts résiduels à la fin du tour ; exceptions comme Cran (Guts), Façade (Facade), Ignifugé (Heatproof) et Garde Magik (Magic Guard). |
| Paralysie | Réduit normalement la Vitesse à 50 % et donne 25 % de risque de ne pas pouvoir agir. | Test avant l'action ; Pied Véloce (Quick Feet) modifie le traitement de la Vitesse. |
| Sommeil | Empêche normalement d'utiliser une attaque pendant 1 à 3 tours d'action. | Le compteur avance au moment où le Pokémon tente d'agir ; il peut se réveiller et agir au même tour. Blabla Dodo (Sleep Talk) et Ronflement (Snore) sont des exceptions. Repos a une durée définie séparément. |
| Gel | Empêche normalement d'agir. Le Pokémon a 20 % de chances de dégeler lorsqu'il tente une action. | Certaines attaques peuvent dégeler leur utilisateur ; une attaque Feu qui touche peut dégeler sa cible. |
| Poison | Retire normalement 1/8 des PV max à la fin du tour. | Dégâts résiduels ; Soin Poison (Poison Heal), Garde Magik et autres effets peuvent modifier/annuler les dégâts. |
| Empoisonnement grave | Commence à 1/16 des PV max, puis augmente d'un incrément de 1/16 à chaque résolution de dégâts, jusqu'au plafond de progression prévu par le moteur. | Le compteur de gravité repart au premier palier lorsque le Pokémon revient sur le terrain. |

Les dégâts résiduels sont calculés à partir des PV maximum de référence du Pokémon et doivent respecter le minimum de dégâts du moteur lorsque la règle l'impose. Il faut gérer les K.-O. et les effets de guérison dans le bon ordre, et ne pas appliquer deux fois le même résidu.

**Immunités de type de base :**
- Les Pokémon Feu ne peuvent normalement pas être brûlés.
- Les Pokémon Électrik ne peuvent normalement pas être paralysés (règle introduite en Gen 6). Les Pokémon Sol ne sont pas immunisés à la paralysie en général ; ils sont notamment immunisés à certaines attaques Électrik, ce qui est une règle différente.
- Les Pokémon Glace ne peuvent normalement pas être gelés.
- Les Pokémon Poison et Acier ne peuvent normalement pas être empoisonnés.
- Ces immunités peuvent avoir des exceptions explicites : Corrosion permet notamment d'empoisonner des cibles qui seraient normalement immunisées ; capacités et effets spécifiques peuvent aussi protéger d'un statut.

Autres protections et interactions à prendre en compte : Immunité (Vaccin) protège du poison ; Ignifu-Voile (Water Veil) protège de la brûlure ; Armumagma (Magma Armor) protège du gel ; Insomnia et Esprit Vital (Vital Spirit) protègent du sommeil ; Feuille Garde protège de certains statuts sous le soleil ; Mue peut guérir un statut ; Garde Magik empêche les dégâts indirects sans rendre le Pokémon immunisé au statut lui-même. Cran et Pied Véloce modifient les conséquences de certains statuts plutôt que d'empêcher leur application. Corps Ardent peut au contraire infliger une brûlure au contact : ce n'est pas une immunité. Ne pas coder une liste d'immunités en dur dans les types : les capacités, objets, terrains, attaques et effets doivent participer à une vérification commune d'application du statut. Les noms français affichés doivent être liés au catalogue localisé du jeu.

### 6.2 États volatils courants

| État | Comportement de référence |
|---|---|
| Confusion | Dure normalement 1 à 4 tentatives d'action ; à chaque tentative pendant la confusion, 1/3 de chance de se blesser soi-même au lieu d'exécuter l'attaque. Les dégâts de confusion utilisent une attaque physique interne de puissance 40, avec des règles spécifiques. |
| Apeurement | Empêche d'agir si l'effet se déclenche avant l'action du tour. C'est un effet bref, généralement limité au tour où il est infligé. |
| Attraction | Peut empêcher d'agir selon le tirage et la relation de genre/compatibilité des règles de l'attaque ; certaines capacités y sont immunisées. |
| Piégeage / entrave partielle | Peut empêcher le changement de Pokémon et infliger des dégâts résiduels pendant une durée définie par l'attaque, l'objet ou la capacité à l'origine de l'effet. |
| Recharge | Le Pokémon doit perdre son action de recharge selon les règles de l'attaque utilisée. |
| Verrouillage | Certaines attaques imposent de répéter la même attaque pendant une durée ; la fin de l'effet peut déclencher confusion selon l'attaque. |
| Provoc, Encore, Entrave, Bâillon, Vampigraine, Malédiction et effets apparentés | Chacun a son propre déclencheur, sa durée, ses cibles et ses conditions de retrait ; ne pas les réduire à un compteur générique unique. |

### 6.3 Moments de résolution

Le moteur doit distinguer clairement :
1. **Avant l'action** : sommeil, paralysie complète, gel, confusion, apeurement, recharge, Provoc et verrouillages.
2. **Pendant l'attaque** : immunités, précision, dégâts, effets secondaires, dégel provoqué par une attaque Feu, activation de capacités/objets.
3. **Après l'attaque** : effets déclenchés par un coup reçu, guérisons, recul, drain, baies et capacités.
4. **Fin du tour** : poison, brûlure, empoisonnement grave, piégeage, météo, terrains et effets temporaires, dans leur ordre de priorité.
5. **Changement de Pokémon** : suppression des états volatils ordinaires, conservation des statuts non volatils, réinitialisation du palier de l'empoisonnement grave au retour sur le terrain.

L'ordre exact doit être piloté par les priorités d'événements et les règles spécifiques de chaque effet. Une seule boucle « infliger tous les dégâts de statut » ne serait pas suffisante.

### 6.4 Modèle de données recommandé

Chaque effet de statut devrait déclarer au minimum :
- identifiant stable et nom localisé ;
- famille (non volatil / volatil) ;
- conditions d'application et immunités ;
- durée ou compteur, y compris la règle de décrément ;
- moment et priorité des déclencheurs ;
- formule de dégâts ou conséquence sur l'action ;
- comportement au changement de Pokémon, au K.-O. et à la fin du combat ;
- interactions avec capacités, objets, attaques, types, météo et terrains ;
- tests de référence et cas limites.

Le moteur doit autoriser plusieurs états volatils simultanés, tout en empêchant normalement l'application de deux statuts non volatils à la fois. Il doit aussi traiter les tentatives d'application échouées sans déclencher par erreur les effets associés à un statut réellement appliqué.

### 6.5 Tests de conformité à prévoir

- Brûlure : perte de 1/16 des PV max ; réduction physique ; exceptions Cran, Façade, Ignifugé et Garde Magik.
- Paralysie : Vitesse divisée par deux et 25 % de paralysie complète ; Pied Véloce ; immunité Électrik.
- Sommeil : durée aléatoire 1–3 tours d'action ; réveil avant l'action ; Repos ; Blabla Dodo et Ronflement ; compteur conservé après changement.
- Gel : 20 % de dégel avant l'action ; attaques qui dégèlent ; attaque Feu reçue ; immunité Glace.
- Poison : 1/8 des PV max ; empoisonnement grave progressif ; compteur remis au premier palier au retour ; immunités Poison/Acier et Corrosion.
- Confusion : durée 1–4 tentatives, chance d'auto-blessure de 1/3, dégâts internes et retrait au changement.
- Apeurement : ne bloque que si l'effet est résolu avant l'action de la cible.
- Plusieurs états volatils simultanés ; changement de Pokémon ; K.-O. pendant les résidus ; effets de guérison et capacités déclenchées en chaîne.

### Sources techniques

- Pokémon Showdown, conditions de combat : https://github.com/smogon/pokemon-showdown/blob/master/data/conditions.ts — implémentation consultée des statuts brûlure, paralysie, sommeil, gel, poison, empoisonnement grave, confusion, apeurement et piégeage.
- Bulbapedia, statut : https://bulbapedia.bulbagarden.net/wiki/Status_condition
- Bulbapedia, brûlure : https://bulbapedia.bulbagarden.net/wiki/Burn
- Bulbapedia, paralysie : https://bulbapedia.bulbagarden.net/wiki/Paralysis
- Bulbapedia, sommeil : https://bulbapedia.bulbagarden.net/wiki/Sleep_(status_condition)
- Bulbapedia, confusion : https://bulbapedia.bulbagarden.net/wiki/Confuse

Les valeurs ci-dessus décrivent les combats principaux Gen 9. Les effets particuliers d'attaques, capacités et objets doivent être vérifiés individuellement avant programmation. Les règles d'un autre titre ou d'un format particulier ne doivent pas être mélangées à ce profil.

## 7. Capacités spéciales et objets tenus

Les capacités sont des comportements actifs du moteur, pas de simples descriptions. Elles doivent être résolues par des événements typés, avec conditions, priorités, effets secondaires et règles de suppression. Une capacité peut intervenir à plusieurs moments d'un combat, et certaines sont actives en permanence sans message d'activation.

### 7.1 Données et sélection Gen 9

- Utiliser les identifiants stables des capacités et leurs noms localisés depuis les données importées de PokéAPI.
- Filtrer les capacités et leurs associations aux Pokémon selon les données de Pokémon Écarlate/Violet (groupe de versions Gen 9) ; ne pas considérer qu'une capacité existant dans le catalogue global est automatiquement disponible dans le jeu.
- Distinguer capacité normale, deuxième capacité éventuelle et capacité cachée. Le choix d'une capacité doit être valide pour l'espèce, la forme et le profil de jeu.
- Conserver séparément : identifiant, nom, description, disponibilité Gen 9, Pokémon compatibles, catégorie fonctionnelle, événements écoutés et paramètres d'exécution.
- Les descriptions localisées ne constituent jamais le code de la capacité. Le moteur doit posséder un comportement déterministe et testable pour chaque capacité activée dans Sunset Arise.

Le fichier PokéAPI `abilities.csv` et les associations `pokemon_abilities.csv` constituent une base de données, pas une preuve que toutes les capacités ont déjà un comportement implémenté. Les capacités non retenues ou non encore développées doivent être signalées comme indisponibles, et non simuler un effet à partir de leur texte.

### 7.2 Familles d'événements

Le système doit proposer au minimum les familles de déclenchement suivantes :

| Moment / événement | Exemples de comportements |
|---|---|
| Entrée sur le terrain | Intimidation baisse l'Attaque adverse ; les capacités météo ou terrain installent/changent un effet ; certaines capacités copient ou révèlent une capacité. |
| Action avant l'attaque | Modifie priorité, choix, type, puissance, précision ou cible ; bloque une attaque ou protège l'utilisateur. |
| Calcul des statistiques | Modifie Vitesse, Attaque, Défense, poids ou statistiques effectives ; ignore ou inverse certains rangs. |
| Préparation et calcul des dégâts | Modifie STAB, type, puissance, catégorie, dégâts, critique ou efficacité. |
| Tentative de toucher / immunité | Lévitation protège des attaques Sol selon les règles d'ancrage ; Absorb Volt et Paratonnerre réagissent aux attaques Électrik. |
| Réception d'une attaque | Peau Dure inflige des dégâts au contact ; Corps Ardent peut brûler ; Fermeté peut empêcher un K.-O. direct dans ses conditions. |
| Application d'un statut / changement de rang | Immunise, bloque, détourne, reflète, soigne ou modifie un statut ou une baisse de statistique. |
| Après l'action / après dégâts | déclenche recul, soin, vol d'objet, activation d'une baie ou un effet de riposte. |
| Fin du tour / changement de météo ou terrain | Soin, dégâts résiduels, modification de statistiques ou activation conditionnée par le champ. |
| K.-O. / sortie du terrain | Déclenche un effet de dernier souffle, réinitialise un état temporaire ou met fin à un effet attaché au Pokémon. |

Chaque événement doit avoir un ordre stable et explicite. Plusieurs capacités peuvent répondre au même événement : il faut respecter les priorités, l'ordre des Pokémon concernés, les conditions de validité et les effets qui peuvent interrompre ou annuler la résolution.

### 7.3 Interactions et suppression des capacités

Le moteur doit prévoir des opérations distinctes, qui ne sont pas interchangeables :

- **Suppression temporaire** : une capacité reste celle du Pokémon mais ne produit momentanément plus ses effets.
- **Remplacement / échange / copie** : changer la capacité active ou copier celle d'un autre Pokémon, selon les restrictions propres à l'effet.
- **Neutralisation par une attaque** : par exemple, une attaque peut empêcher l'activation de certaines capacités.
- **Contournement ciblé** : Brise Moule, Téra-Voltage et TurboBrasier permettent à certaines attaques d'ignorer des capacités défensives de la cible, sans désactiver universellement toutes les capacités.
- **Gaz Inhibiteur** : neutralise la plupart des capacités actives sur le terrain selon ses exceptions ; son entrée et sa sortie doivent déclencher les mises à jour nécessaires.
- **Garde-Capacité** : protège la capacité du porteur contre plusieurs formes de suppression/contournement, avec exceptions spécifiques.
- **Capacités persistantes ou liées au terrain** : une capacité qui installe une météo ou un terrain ne doit pas être confondue avec l'effet météo/terrain lui-même.

Les opérations de copie, échange et suppression doivent vérifier les capacités non modifiables, les formes, les espèces, les capacités qui ne peuvent pas être copiées et les effets déjà actifs. Il ne faut pas simplement écrire « désactiver capacité » comme une opération unique.

### 7.4 Exemples Gen 9 servant de tests de référence

| Capacité | Comportement à couvrir |
|---|---|
| Adaptabilité | Renforce le STAB ; le calcul doit être combiné correctement avec le STAB Téracristal. |
| Intimidation | À l'entrée, baisse normalement l'Attaque des adversaires concernés d'un rang ; les protections et capacités de blocage des baisses s'appliquent. |
| Lévitation | Rend normalement immunisé aux attaques Sol, sauf exceptions d'ancrage, suppression ou contournement. |
| Absorb Volt / Absorb Eau / Absorb Feu | Réagissent à des attaques de leur type et appliquent leur effet propre (soin, boost ou autre) ; ne pas confondre immunité et simple réduction de dégâts. |
| Paratonnerre | Attire certaines attaques Électrik en combat multiple, y est immunisé et augmente l'Attaque Spéciale selon ses règles. |
| Absorb Volt | Rend normalement immunisé aux attaques Électrik admissibles et soigne le porteur. |
| Motorisé (Electromorphosis) | Après avoir été touché par une attaque, charge la prochaine attaque Électrik ; ce n'est pas une capacité d'absorption ni de redirection. |
| Brise Moule | Permet à certaines attaques de contourner les capacités défensives ciblées ; ne supprime pas définitivement la capacité. |
| Fermeté | Peut laisser le Pokémon à 1 PV lorsqu'il subit un coup qui l'aurait mis K.-O. depuis ses PV complets, selon les conditions Gen 9. |
| Corps Ardent / Peau Dure | Réagissent respectivement à certains contacts ou attaques ; appliquer les probabilités, conditions de contact et immunités adéquates. |
| Multécaille | Réduit les dégâts reçus lorsque le Pokémon est à ses PV complets, selon les conditions de l'attaque. |
| Protosynthèse / Charge Quantique | Activent un bonus lié au soleil ou au Champ Électrifié, ou à l'Énergie Booster ; choisissent la statistique concernée selon les règles de la capacité. |
| Imposteur | Transforme le Pokémon selon les règles de Copie, avec restrictions sur la cible et les éléments copiables. |
| Déguisement | Absorbe/annule le premier coup admissible et change d'état ; les dégâts de rupture et interactions de forme doivent être gérés. |
| Protéen / Libéro | Changent le type selon l'attaque, avec une activation limitée à une fois par entrée sur le terrain en Gen 9 ; ne pas réutiliser sans filtre les règles des générations antérieures. |

Cette liste est un échantillon de conformité, pas un catalogue complet des capacités. Chaque capacité retenue dans le jeu doit disposer de ses propres conditions et tests. Les noms d'exemples doivent être reliés aux identifiants de données et à la localisation française validée.

### 7.5 Modèle d'implémentation recommandé

Chaque capacité implémentée doit déclarer :
- son identifiant, sa génération de disponibilité et ses espèces/formes compatibles ;
- les événements auxquels elle répond ;
- la priorité et l'ordre de résolution ;
- les conditions d'activation et les cibles concernées ;
- les modifications d'état, statistiques, types, dégâts ou effets de champ ;
- les règles d'immunité, suppression, contournement, copie et remplacement ;
- les interactions avec objets, attaques, statuts, météo, terrains, Téracristallisation et autres capacités ;
- les messages de combat et tests unitaires associés.

Prévoir un registre d'événements centralisé (par exemple `onStart`, `onBeforeMove`, `onModifyAtk`, `onTryHit`, `onDamagingHit`, `onResidual`, `onEnd`) et un contexte de combat contrôlé. Les noms d'événements sont des concepts d'architecture, pas une obligation de recopier l'API d'un simulateur tiers.

### 7.6 Tests de conformité à prévoir

- Entrée sur le terrain : Intimidation, météo, terrains et capacités qui se déclenchent simultanément.
- Calcul des dégâts : Adaptabilité, Multécaille, capacités de réduction, immunités et Brise Moule.
- Contact : Corps Ardent et Peau Dure ; vérifier attaques de contact/non-contact et protections.
- Immunités : Lévitation, absorptions de type et effets de ciblage/détournement.
- Statuts et rangs : capacités qui empêchent, reflètent, inversent ou guérissent les effets.
- Suppression : Gaz Inhibiteur, attaque de suppression, Garde-Capacité et sortie du terrain.
- Gen 9 : Protosynthèse, Charge Quantique, Protéen et Libéro avec leurs restrictions modernes.
- Copie/échange : Imposteur, Trace, Échange, Passe-Passe des capacités lorsque permis ; vérifier les exceptions.
- K.-O. et fin du tour : capacités à activation unique, effets de dernier souffle et effets résiduels.

### 7.7 Objets tenus : frontière fonctionnelle

Les objets doivent utiliser le même système d'événements, mais rester un système de données et de règles séparé des capacités. Ils peuvent être consommés, retirés, échangés, bloqués ou rendus inopérants. Il faut notamment distinguer :
- effet permanent tant que l'objet est tenu ;
- déclenchement conditionnel (PV bas, attaque reçue, statut, fin de tour) ;
- consommation unique (baie, Énergie Booster, etc.) ;
- objet activé à l'entrée ou lors d'un changement ;
- objet qui modifie les dégâts, statistiques, priorité, précision ou effets de statut ;
- objet dont l'effet est empêché par Klutz, Embargo, Magicien, Dégommage ou d'autres interactions.

Exemples Gen 9 de tests conjoints capacités/objets : Énergie Booster avec Protosynthèse/Charge Quantique ; Garde-Capacité face à Gaz Inhibiteur et Brise Moule ; Ceinture Force avec dégâts de K.-O. direct ; Baies avec statut ou seuil de PV ; objets Choix avec verrouillage d'attaque. Ces interactions doivent être testées dans leur contexte, pas par une simple règle « l'objet augmente une statistique ».


## 8. Terrain, météo et effets de côté

Le champ de bataille doit pouvoir contenir des effets persistants ou temporaires :
- météo (soleil, pluie, tempête de sable, grêle remplacée par neige dans les règles modernes) ;
- terrains (Électrik, Herbu, Brumeux et Psy) ;
- écrans et protections d'équipe ;
- pièges et hazards à l'entrée sur le terrain ;
- effets de salle ou d'ordre du tour ;
- effets ciblant un côté entier ou plusieurs Pokémon.

Chaque effet doit avoir une durée, des conditions d'activation, des interactions et un moment de résolution clairement définis. Les combats doubles peuvent ajouter des cibles multiples, des attaques de zone et des règles de réduction des dégâts ; leur prise en charge est un choix de format à documenter séparément.

## 9. Téracristallisation et type Stellaire

La Téracristallisation est une mécanique emblématique de la génération 9 et doit être traitée comme une mécanique de référence dans l'étude du système moderne.

Son modèle doit couvrir au minimum :
- le type Téracristal du Pokémon ;
- le changement de type défensif pendant la transformation ;
- les conséquences sur les faiblesses, résistances et immunités ;
- les règles STAB lorsque le type d'une attaque correspond au type d'origine, au type Téracristal ou aux deux ;
- le traitement particulier du type Stellaire et de ses bonus ;
- la durée/consommation de la transformation et les conditions d'activation propres au combat.

La disponibilité en jeu, le moment où le joueur y accède et les restrictions narratives de Sunset Arise restent des paramètres de conception. La référence Gen 9 ne signifie pas que la mécanique doit être offerte dès le début de l'aventure.

## 10. Apprentissage et données de combat

Les listes d'attaques doivent être extraites des groupes de versions Gen 9 dans PokéAPI, puis adaptées au rythme et à l'équilibrage de Sunset Arise. Il ne faut jamais mélanger sans filtre les apprentissages de toutes les générations.

Les données de base des Pokémon, types, attaques, capacités et objets doivent rester séparées des règles d'exécution. Les CSV importés sont la référence de données ; les règles du moteur déterminent comment ces données agissent en combat.

## 11. Architecture recommandée

Séparer le système en modules testables :

1. **Battle State** : Pokémon actifs, PV, PP, statuts, rangs, objets, capacités, météo, terrains et effets de côté.
2. **Turn Resolver** : choix, priorité, Vitesse, interruptions et phases de tour.
3. **Move Resolver** : validité, cible, précision, immunité, coups, dégâts et effets secondaires.
4. **Damage Calculator** : formule Gen 9, modificateurs, arrondis, critiques et Téracristallisation.
5. **Status & Volatile Effects** : statuts majeurs et états temporaires.
6. **Ability & Item Events** : déclencheurs et interactions.
7. **Field Effects** : météo, terrains, écrans, pièges et effets de salle.
8. **Progression Data** : statistiques, attaques apprises, capacités, objets et exceptions Sunset Arise.

Chaque module devra disposer de tests de cas simples, de cas limites et d'interactions entre effets. Les résultats devront être comparables à un simulateur de référence pour les cas Gen 9 couverts.

## 12. Sources techniques et limites

Sources de référence consultées :
- PokéAPI : https://github.com/PokeAPI/pokeapi — données structurées et historiques des Pokémon.
- Pokémon Showdown : https://github.com/smogon/pokemon-showdown — simulateur ouvert dont les données et comportements décrivent un modèle de combat Gen 9 ; notamment `data/scripts.ts`, `data/conditions.ts`, `data/abilities.ts` et `data/items.ts`.
- Smogon Damage Calculator : https://github.com/smogon/damage-calc — implémentation de calculs de dégâts par génération, avec un module partagé Gen 7/8/9 dans `calc/src/mechanics/gen789.ts`. Son README précise que la couche de données du calculateur doit rester synchronisée avec Pokémon Showdown.
- Bulbapedia — dégâts : https://bulbapedia.bulbagarden.net/wiki/Damage
- Bulbapedia — modificateurs de statistiques : https://bulbapedia.bulbagarden.net/wiki/Stat_modifier

Pokémon Showdown et le calculateur Smogon sont utilisés ici comme références techniques de comportement, pas comme code copié dans Sunset Arise. Toute réutilisation future de code devra faire l'objet d'une vérification de licence, d'attribution et de compatibilité. Les pages encyclopédiques servent à recouper les règles et ne remplacent pas les tests.

Cette étape est une documentation de conception. Aucun moteur n'a été développé ou testé, aucune formule n'a encore été intégrée dans le jeu, et la compatibilité exacte de toutes les attaques/capacités/objets n'a pas été validée. Les formats de combat, le rythme de progression, les restrictions de Téracristallisation et les adaptations propres au scénario restent à décider.

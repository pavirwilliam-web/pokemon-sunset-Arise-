# Registre de rencontres de référence — Run & Bun 1.07 / P1.11

**Responsable :** IA2 — P1  
**Statut :** extraction documentaire initiale, partielle ; aucune validation du runtime IA  
**Périmètre :** relier les données publiées des rencontres Run & Bun aux branches IA documentées, afin d'identifier les interactions à couvrir. Ce registre ne définit pas les équipes de Pokémon Sunset Arise.

## 1. Sources et méthode

Source primaire de contenu consultée : Nuzlocke Atlas, page « Run & Bun trainer list and boss battles », contrôlée contre la version 1.07, section Boss battles : https://nuzlockeatlas.com/run-and-bun/boss-battles/ (consultation du 22 décembre 2026). La page indique que les équipes détaillées des combats importants sont copiées de la feuille Trainer Battles de Dekzeh ; elle distingue les onglets/splits, les lieux et les marqueurs [Boss], [Double], [Tag Battle], [Tag Partner] et [Optional].

Règles :
- recopier les espèces, niveaux, capacités, objets, natures et attaques uniquement lorsqu'ils sont publiés ;
- conserver l'ordre de l'équipe tel qu'affiché ;
- ne pas inférer le format si le libellé ne le déclare pas ;
- distinguer une mécanique potentiellement activable par le moveset de son activation réelle en combat ;
- le guide Croven 1.07 décrit le scoring, mais déclare ne pas être exhaustif ; l'équipe publiée ne prouve pas à elle seule le comportement interne du runtime ;
- les copies Atlas/feuille et calculateur communautaire ne sont pas des preuves indépendantes si elles dérivent de la même source.

## 2. Fiche de rencontre — première tranche

### RB-ENC-001 — Team Aqua Grunt Petalburg Woods

- **Lieu / split :** Route 104 / Brawly Split
- **Étiquette source :** Boss
- **Format :** non explicitement indiqué dans la carte consultée ; ne pas inférer Singles/Doubles.
- **Équipe publiée :**
  1. Carvanha Lv 11 — Rough Skin ; Oran Berry ; Naive ; Bite, Water Pulse, Aqua Jet, Poison Fang.
  2. Croagunk Lv 12 — Poison Touch ; Salac Berry ; Hasty ; Belch, Rock Smash, Poison Sting, Fake Out.
  3. Exeggcute Lv 11 — Harvest ; Oran Berry ; Relaxed ; Confusion, Bullet Seed, Leech Seed, Stun Spore.
- **Branches IA pertinentes à couvrir (applicabilité, pas prédiction) :**
  - priorité : Aqua Jet et Fake Out ;
  - statut/contrôle : Leech Seed et Stun Spore ;
  - poison/contact : Poison Fang, Poison Touch, Poison Sting ;
  - multi-coups : Bullet Seed ;
  - objets/capacités : Oran Berry, Salac Berry, Harvest, Rough Skin.
- **Inconnus :** IA choisit-elle le format par simple/double ? Quantités et règles d'activation/consommation des objets ; statistiques exactes du joueur connues par le profil ; règles de coordination si double.
- **Statut :** contenu de l'équipe SOURCE_VERIFIED via Atlas ; format et comportement de sélection UNKNOWN.

### RB-ENC-002 — Team Aqua Grunt Museum #1

- **Lieu / split :** Slateport Museum / Brawly Split
- **Étiquette source :** Boss
- **Format :** non explicitement indiqué dans la carte consultée.
- **Équipe publiée :**
  1. Murkrow Lv 15 — Insomnia ; Lum Berry ; Jolly ; Wing Attack, Payback, Night Shade.
  2. Skrelp Lv 16 — Poison Point ; Black Sludge ; Timid ; Water Pulse, Acid, Protect, Toxic.
  3. Tirtouga Lv 16 — Solid Rock ; Rindo Berry ; Sassy ; Ancient Power, Brine, Aqua Jet, Mud Shot.
- **Branches IA pertinentes à couvrir :**
  - protection : Protect ;
  - statut : Toxic ;
  - priorité : Aqua Jet ;
  - dégâts spéciaux/conditionnels : Brine, Night Shade ;
  - immunités et talents : Insomnia, Poison Point, Solid Rock ;
  - objets passifs/baies : Black Sludge, Lum Berry, Rindo Berry.
- **Inconnus :** si l'objet passif est évalué comme ressource défensive dans le scoring ; seuils exacts de Brine ; format et cibles ; interactions de Poison Point avec contact.
- **Statut :** équipe SOURCE_VERIFIED ; implications tactiques à valider par règle guide ; UNKNOWN pour format et sélecteur.

### RB-ENC-003 — Team Aqua Grunt Museum #2

- **Lieu / split :** Slateport Museum / Brawly Split
- **Étiquette source :** Boss
- **Format :** non explicitement indiqué dans la carte consultée.
- **Équipe publiée :**
  1. Mareanie Lv 16 — Merciless ; Black Sludge ; Calm ; Venoshock, Baneful Bunker, Soak, Toxic.
  2. Frillish Lv 15 — Cursed Body ; Lum Berry ; Bold ; Hex, Water Pulse, Shock Wave, Recover.
  3. Whirlipede Lv 16 — Speed Boost ; Rocky Helmet ; Sassy ; Venoshock, Poison Tail, Pin Missile, Rollout.
- **Branches IA pertinentes à couvrir :**
  - synergie poison : Toxic ↔ Venoshock / Merciless ;
  - protection : Baneful Bunker ;
  - conversion de type : Soak ;
  - bonus conditionnel Hex sur cible affectée par statut ;
  - récupération : Recover ;
  - multi-coups : Pin Missile ;
  - branche Rollout à score spécial/exclusion du jet standard selon la matrice B5 ;
  - capacité de vitesse : Speed Boost ; objet de contact : Rocky Helmet.
- **Point de vigilance :** le moveset rend plusieurs branches du guide pertinentes simultanément, mais ne prouve ni leur ordre de calcul ni leur cumul. Le statut empoisonné requis doit être vérifié avant de traiter Venoshock/Merciless comme synergie activée.
- **Statut :** équipe SOURCE_VERIFIED ; séquencement et cumul des branches UNKNOWN/PARTIAL.

### RB-ENC-004 — Leader Brawly

- **Lieu / split :** Dewford Gym / Brawly Split
- **Étiquette source :** Boss
- **Format :** non explicitement indiqué dans la carte consultée.
- **Équipe publiée :**
  1. Kubfu Lv 20 — Inner Focus ; Iapapa Berry ; Jolly ; Brick Break, Mega Punch, Zen Headbutt, Sucker Punch.
  2. Lopunny Lv 19 — Limber ; Eject Button ; Jolly ; Retaliate, Headbutt, Drain Punch.
  3. Combusken Lv 20 — Speed Boost ; Lum Berry ; Naughty ; Double Kick, Incinerate, Thunder Punch, Work Up.
  4. Hitmontop Lv 20 — Technician ; Protective Pads ; Adamant ; Mach Punch, Rock Slide, Fake Out, Pursuit.
  5. Poliwhirl Lv 19 — Water Absorb ; Expert Belt ; Mild ; Bubble Beam, Ice Beam, Hidden Power Grass, Superpower.
  6. Scraggy Lv 21 — Shed Skin ; Eviolite ; Impish ; Feint Attack, Power-Up Punch, Rock Tomb, Rest.
- **Branches IA pertinentes à couvrir :**
  - priorité et historique : Sucker Punch, Mach Punch, Fake Out, Pursuit ;
  - setup : Work Up, Power-Up Punch ;
  - vitesse : Speed Boost ;
  - récupération : Rest avec Shed Skin et Eviolite ;
  - switch/objet : Eject Button (déclenchement moteur distinct d'un choix volontaire IA) ;
  - multi-coups : Double Kick ;
  - capacités défensives et immunités : Inner Focus, Limber, Water Absorb ;
  - couverture et ciblage : Rock Slide en éventuel double, sans inférer le format.
- **Inconnus :** format ; séquence entre effet Eject Button et remplacement ; si le guide décrit le traitement de cet objet déclenché ; présence de ressources d'objets de sac non affichées sur la carte.
- **Statut :** équipe SOURCE_VERIFIED ; format, scheduler et effets de switch UNKNOWN.

## 3. Résultats transversaux de cette tranche

1. Les équipes de rencontre constituent un index de **branches potentiellement applicables**, pas une trace de décisions effectivement choisies.
2. Les mêmes familles réapparaissent dans des contextes différents : priorité, statut, protection, soin, setup, multi-coups, effets d'objet et capacités.
3. Les objets tenus doivent être séparés des objets de sac du dresseur : les cartes consultées renseignent les premiers, pas un stock d'objets de soin utilisables.
4. Un moveset seul ne détermine pas la cible légale, l'état préalable, le PP restant, le score, le tirage probabiliste ou le choix final.
5. Les formats, la simultanéité, le scheduler et les commandes alliées ne doivent pas être déduits de la seule taille de l'équipe ou d'une attaque de zone.

## 4. Champs à poursuivre pour chaque adversaire

| Champ | Règle de collecte | État de la tranche |
|---|---|---|
| ID stable / nom / lieu / split | recopier le libellé source ; garder les variantes Rival | Présent |
| Étiquette [Boss]/[Double]/[Tag]/[Optional] | recopier seulement si explicitement publiée | Boss indiqué ; format non indiqué |
| Espèce / forme / niveau | recopier sans normaliser silencieusement | Présent |
| Talent / objet / nature / attaques | recopier uniquement si la carte détaillée les expose | Présent |
| Ordre des membres | préserver l'ordre de la source | Présent |
| Objet de sac / quantité | ne pas confondre avec objet tenu ; confirmer séparément | Non documenté dans les cartes de cette tranche |
| Format / règles de terrain | source explicite requise | À confirmer |
| Branches IA potentielles | relier à la matrice B5 sans déclarer activation | Première passe |
| Données de combat observées / runtime | preuve d'exécution distincte nécessaire | Non disponible |
| Divergences entre sources | garder les deux valeurs et ouvrir un conflit | À renseigner au fil des recoupements |

## 5. Prochaine extraction

Poursuivre les cartes Boss dans l'ordre du classeur : Roxanne, Chelle, Wattson, Rival (trois branches de starter conservées séparément), Norman, puis les splits suivants jusqu'à la Ligue. Ensuite, extraire l'index des 436 dresseurs pour les champs disponibles (nom, espèce, niveau), sans inventer leurs attaques lorsque la feuille est vide. Les combats Tag doivent conserver la ligne partenaire distincte ; les colonnes ne sont pas séparées par camp dans la source Atlas. Les formats Singles/Doubles de la Ligue doivent rester deux variantes lorsque la feuille les publie séparément.

**Aucune équipe de Sunset Arise n'est définie ici. Aucun profil Type 1 n'est dérivé. Aucun code, test moteur, fixture ou benchmark n'est créé/exécuté.**

## 6. Références

- Nuzlocke Atlas, [Run & Bun trainer list and boss battles](https://nuzlockeatlas.com/run-and-bun/boss-battles/), sections Team Aqua Grunt Petalburg Woods, Team Aqua Grunt Museum #1/#2 et Leader Brawly ; dernière vérification affichée sur la page : 12 décembre 2026.
- Nuzlocke Atlas, [Run & Bun overview and documentation index](https://nuzlockeatlas.com/run-and-bun/), pour la portée des feuilles Trainer Battles et AI Document 1.07.
- Matrice interne : `docs/battle/B5_RUN_AND_BUN_FUNCTIONAL_COVERAGE_MATRIX.md`.

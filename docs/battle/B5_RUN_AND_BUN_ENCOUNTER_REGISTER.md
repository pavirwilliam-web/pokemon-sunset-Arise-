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


## 7. Fiches de rencontre — deuxième tranche

### RB-ENC-005 — Leader Roxanne

- **Lieu / split :** Rustboro Gym / Roxanne Split ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte consultée.
- **Équipe publiée :**
  1. Bisharp Lv 23 — Defiant ; Focus Sash ; Naive ; Iron Head, Knock Off, Brick Break, Grass Knot.
  2. Zygarde-10% Lv 23 — Aura Break ; Soft Sand ; Jolly ; Thousand Arrows, Dragon Claw, Extreme Speed, Skitter Smack.
  3. Aurorus Lv 24 — Refrigerate ; Lum Berry ; Hasty ; Body Slam, Power Gem, Discharge, Earth Power.
  4. Carracosta Lv 24 — Solid Rock ; Rindo Berry ; Quiet ; Razor Shell, Ancient Power, Aqua Jet, Zen Headbutt.
  5. Lunatone Lv 25 — Levitate ; Weakness Policy ; Timid ; Stored Power, Ancient Power, Icy Wind, Hypnosis.
  6. Solrock Lv 25 — Levitate ; Lum Berry ; Jolly ; Rock Slide, Psycho Cut, Stomping Tantrum, Morning Sun.
- **Branches potentiellement pertinentes :** priorités (Extreme Speed, Aqua Jet), contrôle de vitesse (Icy Wind), sommeil (Hypnosis), setup/boost conditionnel (Stored Power après boosts éventuels), soin (Morning Sun), Focus Sash, Weakness Policy, attaques de zone possibles (Discharge/Rock Slide) sans inférer le format.
- **Inconnus :** format ; déclenchement et exploitation de Weakness Policy ; ordre de calcul des dégâts de zone et du partenaire ; effets précis du terrain et de la météo si présents.
- **Statut :** équipe SOURCE_VERIFIED ; mapping PARTIAL ; format et runtime UNKNOWN.

### RB-ENC-006 — Trainer Chelle Daycare

- **Lieu / split :** Route 117 / Wattson Split ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte consultée.
- **Équipe publiée :**
  1. Lapras Lv 30 — Water Absorb ; Sitrus Berry ; Relaxed ; Frost Breath, Thunderbolt, Body Press, Sing.
  2. Rhydon Lv 32 — Rock Head ; Eviolite ; Careful ; Drill Run, Rock Slide, Double-Edge, Stealth Rock.
  3. Togekiss Lv 30 — Super Luck ; Scope Lens ; Timid ; Air Cutter, Draining Kiss, Mystical Fire, Grass Knot.
  4. Vespiquen Lv 31 — Pressure ; Lum Berry ; Brave ; Attack Order, Dual Wingbeat, Power Gem, Hidden Power Grass.
  5. Slowbro-Galar Lv 31 — Quick Draw ; Quick Claw ; Careful ; Poison Jab, Zen Headbutt, Whirlpool, Slack Off.
  6. Delcatty Lv 32 — Normalize ; Silk Scarf ; Jolly ; Last Resort, Fake Out.
- **Branches potentiellement pertinentes :** high-crit (Frost Breath, Air Cutter, Attack Order) et synergie Super Luck/Scope Lens ; multi-coups (Dual Wingbeat) ; Fake Out/Last Resort ; hazards (Stealth Rock) ; soin (Draining Kiss, Slack Off) ; contrôle/trapping potentiel (Whirlpool) ; effets d'ordre/initiative (Quick Draw, Quick Claw).
- **Point de vigilance :** les moves à taux critique élevé et les objets/capacités augmentant les critiques peuvent satisfaire plusieurs critères du guide, mais le cumul exact ne doit pas être extrapolé au-delà de la branche documentée. Pressure et les effets d'objet peuvent influencer les ressources/états sans être des bonus de score automatiques.
- **Inconnus :** format ; règles de calcul/ordre des critiques ; éventuelle interaction entre Quick Draw et Quick Claw ; objet de sac du dresseur.
- **Statut :** équipe SOURCE_VERIFIED ; branches critiques et multi-coups PARTIAL ; format et cumul UNKNOWN.

### RB-ENC-007 — Leader Wattson

- **Lieu / split :** Mauville Gym / Wattson Split ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte consultée.
- **Équipe publiée :**
  1. Magnezone Lv 34 — Sturdy ; Custap Berry ; Quiet ; Discharge, Flash Cannon, Explosion, Hidden Power Grass.
  2. Lanturn Lv 35 — Volt Absorb ; Leftovers ; Bold ; Discharge, Scald, Ice Beam, Thunder Wave.
  3. Rotom-Fan Lv 35 — Levitate ; Lum Berry ; Timid ; Discharge, Air Slash, Hex, Will-O-Wisp.
  4. Zeraora Lv 35 — Volt Absorb ; Shuca Berry ; Naughty ; Plasma Fists, Close Combat, Knock Off, Grass Knot.
  5. Eelektross Lv 34 — Levitate ; Leftovers ; Careful ; Thunder Punch, Aqua Tail, Drain Punch, Coil.
  6. Ampharos-Mega Lv 35 — Mold Breaker ; Ampharosite ; Modest ; Discharge, Dragon Breath, Rest, Sleep Talk.
- **Branches potentiellement pertinentes :** Explosion/sacrifice ; Sturdy + Custap Berry et risque de K.-O. ; attaques de zone potentielles (Discharge) sans conclure au format ; paralysie (Thunder Wave) ; synergie Will-O-Wisp/Hex ; setup (Coil) ; soin et sommeil (Rest/Sleep Talk) ; immunités électriques (Volt Absorb) et immunités/effets de type (Levitate) ; Méga-Évolution selon B7.
- **Points de vigilance :** la présence d'Ampharos-Mega dans la carte prouve la forme de l'équipe publiée, pas à elle seule le mécanisme d'activation en combat ni le moment de transformation. Explosion est une branche sacrificielle dont les scores complets restent partiellement documentés. Discharge et l'équipe de six ne permettent pas d'inférer un combat double.
- **Inconnus :** format ; activation/ordre de la Méga-Évolution ; interaction exacte Sturdy/Custap/Explosion ; règles de ciblage spread ; statut de Rest/Sleep Talk au regard des conditions de sommeil.
- **Statut :** équipe SOURCE_VERIFIED ; mapping PARTIAL ; format, scheduler et interactions runtime UNKNOWN.

## 8. Résultat comparatif de la deuxième tranche

- Roxanne ajoute une combinaison visible de priorités, vitesse, sommeil, soin, Focus Sash et Weakness Policy.
- Chelle réunit plusieurs déclencheurs de critiques et une attaque multi-coups ; elle constitue un bon cas de contrôle de non-double-comptage entre move high-crit, capacité et objet.
- Wattson rassemble plusieurs couches qui doivent rester séparées : sacrifice/Explosion, prévention de K.-O. (Sturdy), priorité/initiative d'objet, statuts et Hex, soin, setup et transformation B7.
- Les trois cartes restent sans format explicite dans la transcription consultée ; le format demeure UNKNOWN.

La deuxième tranche porte le total du registre à sept cartes Boss détaillées. Elle ne couvre toujours pas l'ensemble des 436 noms annoncés dans l'index Atlas. Aucune règle de scoring n'est déduite de la seule composition des équipes.


## 9. Fiches de rencontre — troisième tranche

### RB-ENC-008 — Rival Cycling Road (branche Sceptile)

- **Lieu / split :** Route 110 / Norman Split ; étiquette Boss.
- **Format :** non explicitement indiqué.
- **Équipe publiée :**
  1. Indeedee Lv 37 — Psychic Surge ; Light Clay ; Timid ; Hyper Voice, Expanding Force, Light Screen, Reflect.
  2. Sceptile Lv 38 — Unburden ; White Herb ; Mild ; Leaf Storm, Leaf Blade, Acrobatics, Nature Power.
  3. Houndoom Lv 36 — Unnerve ; Power Herb ; Hasty ; Flamethrower, Dark Pulse, Pursuit, Solar Beam.
  4. Kingdra Lv 36 — Sniper ; Lum Berry ; Careful ; Liquidation, Breaking Swipe, Iron Head, Dragon Dance.
  5. Hawlucha Lv 36 — Unburden ; Psychic Seed ; Adamant ; Drain Punch, Acrobatics, Bulk Up, Roost.
  6. Granbull Lv 36 — Intimidate ; Assault Vest ; Careful ; Play Rough, Earthquake, Payback, Counter.
- **Branches potentielles :** Psychic Terrain/Expanding Force ; Light Clay + écrans ; White Herb et Leaf Storm ; Pursuit ; Power Herb/Solar Beam ; Dragon Dance/Bulk Up ; Roost ; Earthquake/Counter ; synergie Psychic Seed/Unburden à traiter seulement selon règles de combat, sans inventer un score IA.
- **Inconnus :** branche de rival effectivement rencontrée ; format ; interaction terrain/Expanding Force et synergies objets ; cibles et coordination.

### RB-ENC-009 — Rival Cycling Road (branche Blaziken)

- **Lieu / split :** Route 110 / Norman Split ; étiquette Boss.
- **Format :** non explicitement indiqué.
- **Équipe publiée :**
  1. Indeedee Lv 37 — Psychic Surge ; Light Clay ; Timid ; Hyper Voice, Expanding Force, Light Screen, Reflect.
  2. Blaziken Lv 38 — Speed Boost ; White Herb ; Lonely ; Overheat, Close Combat, Blaze Kick, Stone Edge.
  3. Kingdra Lv 36 — Sniper ; Leftovers ; Adamant ; Liquidation, Scale Shot, Iron Head, Dragon Dance.
  4. Tsareena Lv 36 — Sweet Veil ; Assault Vest ; Jolly ; Trop Kick, Knock Off, Triple Axel, Low Kick.
  5. Weavile Lv 36 — Inner Focus ; Focus Sash ; Jolly ; Night Slash, Pursuit, Icicle Spear, Low Kick.
  6. Alcremie Lv 36 — Sweet Veil ; Psychic Seed ; Bold ; Dazzling Gleam, Stored Power, Acid Armor, Recover.
- **Branches potentielles :** Psychic Terrain/Expanding Force/écrans ; Speed Boost + Overheat/White Herb ; Dragon Dance ; Scale Shot/Triple Axel/Icicle Spear (multi-coups) ; Pursuit ; Acid Armor/Stored Power/Recover ; Focus Sash.
- **Inconnus :** branche réellement rencontrée ; format ; nombre de coups/variance des multi-coups ; coordination du terrain et des attaques.

### RB-ENC-010 — Rival Cycling Road (branche Swampert)

- **Lieu / split :** Route 110 / Norman Split ; étiquette Boss.
- **Format :** non explicitement indiqué.
- **Équipe publiée :**
  1. Indeedee Lv 37 — Psychic Surge ; Light Clay ; Timid ; Hyper Voice, Expanding Force, Light Screen, Reflect.
  2. Swampert Lv 38 — Torrent ; Rindo Berry ; Careful ; Earthquake, Liquidation, Avalanche, Curse.
  3. Tsareena Lv 36 — Sweet Veil ; Assault Vest ; Jolly ; Trop Kick, Knock Off, Triple Axel, Low Kick.
  4. Houndoom Lv 36 — Unnerve ; Power Herb ; Hasty ; Flamethrower, Dark Pulse, Pursuit, Solar Beam.
  5. Hawlucha Lv 36 — Unburden ; Psychic Seed ; Adamant ; Close Combat, Acrobatics, Zen Headbutt, Swords Dance.
  6. Gardevoir Lv 36 — Synchronize ; Focus Sash ; Timid ; Moonblast, Psyshock, Icy Wind, Destiny Bond.
- **Branches potentielles :** Earthquake et exposition du partenaire ; Curse/Swords Dance ; Psychic Terrain/écrans ; multi-coups Triple Axel ; Pursuit ; Destiny Bond ; Focus Sash ; Power Herb/Solar Beam.
- **Inconnus :** branche réellement rencontrée ; format ; calcul des dégâts alliés d'Earthquake ; ordre et coordination des choix.

### RB-ENC-011 — Leader Norman

- **Lieu / split :** Petalburg Gym / Norman Split ; étiquette Boss.
- **Format :** non explicitement indiqué.
- **Équipe publiée :**
  1. Porygon2 Lv 41 — Download ; Eviolite ; Modest ; Tri Attack, Ice Beam, Recover, Thunder Wave.
  2. Azumarill Lv 40 — Huge Power ; Sitrus Berry ; Jolly ; Play Rough, Waterfall, Aqua Jet, Body Slam.
  3. Diggersby Lv 40 — Huge Power ; Focus Sash ; Jolly ; Earthquake, Body Slam, Quick Attack, Foul Play.
  4. Meloetta Lv 41 — Serene Grace ; Lum Berry ; Jolly ; Close Combat, Body Slam, Zen Headbutt, Relic Song.
  5. Cinccino Lv 42 — Skill Link ; King's Rock ; Jolly ; Tail Slap, Bullet Seed, Rock Blast, Triple Axel.
  6. Pidgeot-Mega Lv 42 — No Guard ; Pidgeotite ; Timid ; Hurricane, Hyper Voice, Heat Wave, Hidden Power Grass.
- **Branches potentielles :** soin/statut (Recover, Thunder Wave) ; priorité (Aqua Jet, Quick Attack) ; multi-coups et Skill Link (Tail Slap, Bullet Seed, Rock Blast, Triple Axel) ; Relic Song et bonus spécial ; objets de survie/soin (Sitrus, Focus Sash) ; Méga-Évolution B7 ; attaque de zone potentielle Hyper Voice/Heat Wave selon règles et format.
- **Inconnus :** format ; ordre et traitement des multi-coups/critiques ; moment de Méga-Évolution ; cumul des bonus Relic Song/K.-O. ; règles de cible et scheduler.

## 10. Résultat comparatif de la troisième tranche

- Les trois branches de rival sont des variantes de contenu explicitement séparées par le classeur ; l'Atlas précise que la source ne permet pas de déterminer quelle ligne est rencontrée dans une partie donnée. Elles ne doivent donc pas être fusionnées en une équipe hybride.
- Les trois variantes partagent Indeedee avec Psychic Surge, Light Clay, Expanding Force et écrans : c'est une répétition de contenu, pas la preuve d'une politique IA ou d'un format double.
- Les branches starter modifient fortement les interactions à couvrir : Unburden/White Herb et Solar Beam ; Speed Boost/Overheat et plusieurs multi-coups ; Earthquake/Curse et Destiny Bond.
- Norman concentre Huge Power, priorité, Sitrus/Focus Sash, Relic Song, Skill Link et une forme Méga. Ces données donnent des cas de couverture supplémentaires, sans révéler l'ordre du scoring.
- Quatre nouvelles cartes portent le registre à onze cartes détaillées. Les formats de ces cartes ne sont pas explicitement indiqués ; ils restent UNKNOWN.


## 11. Fiches de rencontre — quatrième tranche

### RB-ENC-012 — Winstrate Vito (Fallarbor)

- **Lieu / split :** Fallarbor / Flannery Split ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte source.
- **Équipe publiée :**
  1. Alakazam Lv 48 — Inner Focus ; Focus Sash ; Timid ; Psychic, Aura Sphere, Shadow Ball, Charge Beam.
  2. Crobat Lv 47 — Inner Focus ; Lum Berry ; Timid ; Sludge Bomb, Heat Wave, Giga Drain, Nasty Plot.
  3. Breloom Lv 47 — Technician ; Fighting Gem ; Jolly ; Sky Uppercut, Mach Punch, Bullet Seed, Spore.
  4. Crawdaunt Lv 47 — Adaptability ; Water Gem ; Jolly ; Crabhammer, Knock Off, Aqua Jet, Close Combat.
  5. Swellow Lv 47 — Scrappy ; Life Orb ; Hasty ; Boomburst, Brave Bird, Heat Wave, Quick Attack.
  6. Aggron-Mega Lv 48 — Filter ; Aggronite ; Jolly ; Iron Head, Earthquake, Body Press, Autotomize.
- **Branches potentiellement pertinentes :** priorité (Mach Punch, Aqua Jet, Quick Attack) ; multi-coups (Bullet Seed) ; sommeil (Spore) ; setup (Nasty Plot, Charge Beam, Autotomize) ; objets de survie/boost (Focus Sash, Gemmes, Life Orb) ; attaque de zone potentielle (Heat Wave, Boomburst) sans inférer le format ; Méga-Évolution (Aggron-Mega).
- **Inconnus :** format ; traitement du bonus Technician sur Bullet Seed et des Gemmes dans le scoring ; moment/conditions de Méga-Évolution ; choix et cible de Spore.
- **Statut :** équipe SOURCE_VERIFIED via Atlas ; mapping PARTIAL ; format et runtime UNKNOWN.

### RB-ENC-013 — Magma Leader Maxie (Mt. Chimney)

- **Lieu / split :** Mt. Chimney / Flannery Split ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte source.
- **Équipe publiée :**
  1. Crustle Lv 53 — Sturdy ; Red Card ; Jolly ; Stone Edge, Earthquake, Spikes, Stealth Rock.
  2. Wobbuffet Lv 53 — Shadow Tag ; Iapapa Berry ; Timid ; Counter, Mirror Coat, Destiny Bond, Encore.
  3. Aerodactyl Lv 53 — Unnerve ; Dark Gem ; Jolly ; Stone Edge, Dual Wingbeat, Aqua Tail, Pursuit.
  4. Kommo-o Lv 54 — Overcoat ; Leftovers ; Jolly ; Body Press, Dragon Tail, Poison Jab, Iron Defense.
  5. Zarude Lv 54 — Leaf Guard ; Assault Vest ; Jolly ; Power Whip, Darkest Lariat, U-turn, Low Kick.
  6. Camerupt-Mega Lv 54 — Sheer Force ; Cameruptite ; Quiet ; Earth Power, Flamethrower, Rock Slide, Substitute.
- **Branches potentiellement pertinentes :** pièges et anti-switch (Shadow Tag) ; riposte conditionnelle (Counter, Mirror Coat) ; Destiny Bond/Encore ; hazard setup (Spikes, Stealth Rock) ; phazing (Dragon Tail) ; switch offensif (U-turn) ; setup/défense (Iron Defense, Substitute) ; multi-coups (Dual Wingbeat) ; objet de redirection (Red Card) ; Méga-Évolution et attaques de zone potentielles (Rock Slide) sans déduire le format.
- **Inconnus :** format ; critères IA pour Counter/Mirror Coat/Destiny Bond ; interaction Red Card/Shadow Tag et ordre d'effets ; stratégie de hazards et switch ; activation de Camerupt-Mega.
- **Statut :** équipe SOURCE_VERIFIED ; mapping PARTIAL ; format, scheduler et runtime UNKNOWN.

### RB-ENC-014 — Leader Flannery

- **Lieu / split :** Lavaridge Gym / Flannery Split ; étiquettes **Double** et **Boss** explicites.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe publiée :**
  1. Charizard-Mega-Y Lv 58 — Drought ; Charizardite Y ; Timid ; Fire Blast, Heat Wave, Air Slash, Solar Beam.
  2. Salazzle Lv 57 — Corrosion ; Focus Sash ; Timid ; Heat Wave, Sludge Bomb, Fake Out, Endeavor.
  3. Entei Lv 58 — Inner Focus ; Lum Berry ; Naive ; Sacred Fire, Solar Beam, Stone Edge, Extreme Speed.
  4. Incineroar Lv 57 — Intimidate ; Assault Vest ; Sassy ; Overheat, Blaze Kick, Darkest Lariat, Fake Out.
  5. Talonflame Lv 57 — Gale Wings ; Life Orb ; Naive ; Brave Bird, Flare Blitz, Solar Beam, Tailwind.
  6. Marowak-Alola Lv 58 — Rock Head ; Thick Club ; Jolly ; Flare Blitz, Poltergeist, Bonemerang, Detect.
- **Branches potentiellement pertinentes :** sélection en double et évaluation des partenaires/cibles ; Fake Out ; priorité conditionnelle Gale Wings et Extreme Speed ; Tailwind ; Drought et interactions météo/Solar Beam ; Heat Wave en spread ; Endeavor et Focus Sash ; Intimidate ; Detect ; multi-coups Bonemerang ; objets et formes Méga.
- **Point de vigilance :** cette carte est une preuve directe que le format doit être un champ de données par rencontre. Les attaques Heat Wave/Solar Beam ne suffisaient pas à conclure au double ; le marqueur [Double] le confirme ici. Ne pas extrapoler ce format à tous les boss du même split.
- **Inconnus :** algorithme de choix de partenaire/cible, gestion des actions simultanées, ordre de priorité, score des attaques spread, moment de Méga-Évolution, et traitement des synergies Drought/Solar Beam.
- **Statut :** équipe et format SOURCE_VERIFIED ; mapping des branches PARTIAL ; politique de coordination double et runtime UNKNOWN.

## 12. Résultat comparatif de la quatrième tranche

1. Winstrate Vito ajoute un cas combinant priorité, statut sommeil, setup, Gemmes, multi-coups et Méga-Évolution.
2. Maxie Mt. Chimney apporte des branches tactiques distinctes de l'offensive brute : piège, riposte, Destiny Bond, Encore, hazards, phazing, U-turn et Red Card. Il faudra auditer leur légalité et leur score sans supposer qu'un move de statut est choisi uniquement parce qu'il figure dans le set.
3. Flannery est le premier combat double explicitement confirmé de ce registre. Il constitue un cas de référence pour vérifier l'évaluation des couples acteur/partenaire/cible, les attaques spread, Fake Out, Tailwind, météo et priorité.
4. Le total est désormais de quatorze cartes Boss détaillées. Les formats restent UNKNOWN pour les autres cartes qui ne portent pas de marqueur explicite ; aucun format ne doit être propagé d'un combat à l'autre.


## 13. Fiches de rencontre — cinquième tranche

### RB-ENC-015 — Aqua Admin Shelly (Weather Institute)

- **Lieu / split / cap :** Weather Institute / Winona Split ; cap publié 65 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Mienshao Lv 65 — Inner Focus ; Focus Sash ; Jolly ; Close Combat, Reversal, Knock Off, Fake Out.
  2. Nihilego Lv 64 — Beast Boost ; Power Herb ; Timid ; Meteor Beam, Sludge Wave, Power Gem, Stealth Rock.
  3. Dragonite Lv 64 — Multiscale ; Choice Band ; Jolly ; Outrage, Dual Wingbeat, Aqua Tail, Fire Punch.
  4. Tornadus Lv 64 — Defiant ; Flying Gem ; Hasty ; Acrobatics, Knock Off, Heat Wave, Grass Knot.
  5. Lanturn Lv 64 — Volt Absorb ; Assault Vest ; Relaxed ; Thunderbolt, Scald, Volt Switch, Ice Beam.
  6. Blastoise-Mega Lv 65 — Mega Launcher ; Blastoisinite ; Modest ; Surf, Dragon Pulse, Dark Pulse, Shell Smash.
- **Branches potentiellement pertinentes :** Fake Out ; Reversal et Focus Sash ; Knock Off ; Meteor Beam + Power Herb ; Sludge Wave/Heat Wave/Surf comme attaques potentiellement multi-cibles ; Stealth Rock ; Choice Band ; Dual Wingbeat ; Acrobatics + Flying Gem ; Defiant ; Volt Switch ; Méga-Évolution ; setup Shell Smash.
- **Inconnus :** format ; éventuelles cibles alliées des attaques de zone ; déclenchement et moment de Méga-Évolution ; ordre d'application des objets et capacités ; politique de switch après Volt Switch.

### RB-ENC-016 — Trainer Rival Bridge (variante Sceptile)

- **Lieu / split / cap :** Route 119 / Winona Split ; cap publié 66 ; marqueurs **Double** et **Boss** explicites.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe publiée :**
  1. Sceptile-Mega Lv 66 — Lightning Rod ; Sceptilite ; Naive ; Energy Ball, Dragon Pulse, Earthquake, Aura Sphere.
  2. Mantine Lv 65 — Swift Swim ; Life Orb ; Modest ; Hydro Pump, Hurricane, Surf, Helping Hand.
  3. Goodra Lv 65 — Hydration ; Leftovers ; Modest ; Dragon Pulse, Thunder, Muddy Water, Rest.
  4. Raichu-Alola Lv 65 — Surge Surfer ; Focus Sash ; Modest ; Thunder, Psychic, Endeavor, Fake Out.
  5. Lucario Lv 65 — Inner Focus ; Fighting Gem ; Hasty ; Close Combat, Flash Cannon, Vacuum Wave, Terrain Pulse.
  6. Gastrodon Lv 66 — Storm Drain ; Rindo Berry ; Bold ; Earth Power, Muddy Water, Icy Wind, Recover.
- **Branches potentiellement pertinentes :** évaluation acteur/partenaire/cibles en double ; Earthquake, Surf et Muddy Water ; Helping Hand ; Fake Out ; priorité Vacuum Wave ; terrain et Terrain Pulse ; météo/Swift Swim/Hydration ; Storm Drain ; Endeavor/Focus Sash ; Icy Wind ; soins ; Méga-Évolution.

### RB-ENC-017 — Trainer Rival Bridge (variante Blaziken)

- **Lieu / split / cap :** Route 119 / Winona Split ; cap publié 66 ; marqueurs **Double** et **Boss** explicites.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe publiée :**
  1. Blaziken-Mega Lv 66 — Speed Boost ; Blazikenite ; Jolly ; Close Combat, Brave Bird, Thunder Punch, Swords Dance.
  2. Ludicolo Lv 65 — Swift Swim ; Life Orb ; Rash ; Energy Ball, Zen Headbutt, Weather Ball, Fake Out.
  3. Salamence Lv 65 — Intimidate ; Flying Gem ; Timid ; Hurricane, Dragon Pulse, Hydro Pump, Roost.
  4. Heliolisk Lv 65 — Dry Skin ; Focus Sash ; Timid ; Thunder, Hyper Voice, Weather Ball, Grass Knot.
  5. Metagross Lv 65 — Clear Body ; Assault Vest ; Careful ; Meteor Mash, Zen Headbutt, Bullet Punch, Thunder Punch.
  6. Blastoise Lv 66 — Rain Dish ; Leftovers ; Timid ; Muddy Water, Terrain Pulse, Fake Out, Protect.
- **Branches potentiellement pertinentes :** évaluation partenaire/cibles ; Fake Out et Protect ; Bullet Punch ; Intimidate ; Swift Swim/Dry Skin/Rain Dish et météo ; Weather Ball ; attaques potentiellement multi-cibles (Muddy Water, Hyper Voice) ; Flying Gem ; setup Swords Dance ; Méga-Évolution.

### RB-ENC-018 — Trainer Rival Bridge (variante Swampert)

- **Lieu / split / cap :** Route 119 / Winona Split ; cap publié 66 ; marqueurs **Double** et **Boss** explicites.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe publiée :**
  1. Swampert-Mega Lv 66 — Swift Swim ; Swampertite ; Adamant ; Earthquake, High Horsepower, Liquidation, Stone Edge.
  2. Gyarados Lv 65 — Intimidate ; Life Orb ; Naive ; Hurricane, Muddy Water, Waterfall, Thunder.
  3. Dragapult Lv 65 — Clear Body ; Dragon Gem ; Naive ; Shadow Ball, Breaking Swipe, Hydro Pump, Thunder.
  4. Magnezone Lv 65 — Sturdy ; Custap Berry ; Modest ; Thunder, Flash Cannon, Electroweb, Body Press.
  5. Toxicroak Lv 65 — Dry Skin ; Focus Sash ; Hasty ; Gunk Shot, Cross Chop, Vacuum Wave, Fake Out.
  6. Exeggutor-Alola Lv 66 — Harvest ; Iapapa Berry ; Brave ; Wood Hammer, Dragon Hammer, Low Kick, Terrain Pulse.
- **Branches potentiellement pertinentes :** évaluation partenaire/cibles ; Earthquake et Muddy Water ; Breaking Swipe et Electroweb ; Fake Out et Vacuum Wave ; Intimidate ; Sturdy/Custap ; météo/Dry Skin/Swift Swim ; Méga-Évolution ; Terrain Pulse ; interactions de ciblage et de dégâts de zone.

### RB-ENC-019 — Leader Winona

- **Lieu / split / cap :** Fortree Gym / Winona Split ; cap publié 69 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Staraptor Lv 70 — Reckless ; Choice Scarf ; Adamant ; Brave Bird, Double-Edge, Close Combat, U-turn.
  2. Volcarona Lv 69 — Swarm ; Focus Sash ; Timid ; Bug Buzz, Fiery Dance, Psychic, Quiver Dance.
  3. Hawlucha Lv 68 — Unburden ; Flying Gem ; Jolly ; Close Combat, Acrobatics, Stone Edge, Swords Dance.
  4. Celesteela Lv 69 — Beast Boost ; Assault Vest ; Brave ; Heavy Slam, Earthquake, Flamethrower, Rock Slide.
  5. Shaymin-Sky Lv 68 — Serene Grace ; Leftovers ; Timid ; Seed Flare, Air Slash, Earth Power, Aromatherapy.
  6. Altaria-Mega Lv 70 — Pixilate ; Altarianite ; Naive ; Earthquake, Hyper Voice, Flamethrower, Roost.
- **Branches potentiellement pertinentes :** Choice Scarf et ordre de vitesse ; Reckless ; U-turn ; setup Quiver Dance/Swords Dance ; Focus Sash ; Unburden + Flying Gem/Acrobatics ; attaques potentiellement multi-cibles Earthquake/Rock Slide/Hyper Voice ; Aromatherapy ; soins Roost ; Méga-Évolution.
- **Inconnus :** format ; déclencheurs d'Unburden et de Méga-Évolution ; arbitrage entre setup et attaque ; cibles et pénalités des attaques multi-cibles.

## 14. Résultat comparatif de la cinquième tranche

1. Shelly enrichit les cas de couverture par Fake Out, Reversal, Power Herb/Meteor Beam, Defiant, Volt Switch, hazards, attaques potentiellement multi-cibles et Méga-Évolution, sans que son format soit publié.
2. Les trois branches Rival Route 119 portent chacune [Double] + [Boss] : ce sont trois confirmations explicites du format Double, à conserver séparément comme variantes starter. Les attaques de zone, Helping Hand, Fake Out, Protect, priorité, terrain et météo offrent des cas utiles pour la coordination double, mais ne décrivent pas à elles seules la politique runtime.
3. Winona apporte Choice Scarf, Unburden/Flying Gem, setup, U-turn, Aromatherapy, soins, attaques potentiellement multi-cibles et Méga-Évolution. Son format reste UNKNOWN.
4. Le registre atteint dix-neuf cartes Boss détaillées. Il demeure très partiel face aux 436 noms indexés dans l'Atlas ; les équipes ne doivent pas être extrapolées à d'autres rencontres.


## 15. Fiches de rencontre — sixième tranche

### RB-ENC-020 — Trainer Rival Lilycove (variante Sceptile)

- **Lieu / split / cap :** Lilycove / Tate & Liza Split ; cap publié 73 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Garchomp Lv 72 — Rough Skin ; Yache Berry ; Naive ; Earthquake, Dual Chop, Fire Blast, Stealth Rock.
  2. Machamp Lv 72 — No Guard ; Leftovers ; Jolly ; Dynamic Punch, Stone Edge, Knock Off, Substitute.
  3. Alakazam Lv 72 — Inner Focus ; Focus Sash ; Timid ; Psychic, Dazzling Gleam, Shadow Ball, Nasty Plot.
  4. Melmetal Lv 72 — Iron Fist ; Assault Vest ; Careful ; Double Iron Bash, Body Press, Ice Punch, Thunder Punch.
  5. Moltres-Galar Lv 73 — Berserk ; Iapapa Berry ; Timid ; Hurricane, Fiery Wrath, Heat Wave, Agility.
  6. Sceptile-Mega Lv 73 — Lightning Rod ; Sceptilite ; Jolly ; Leaf Blade, Dragon Claw, Earthquake, Swords Dance.
- **Branches potentielles :** hazards ; attaques multi-coups (Dual Chop, Double Iron Bash) ; No Guard/Dynamic Punch ; Substitute ; Focus Sash ; setup Nasty Plot/Agility/Swords Dance ; attaques potentiellement multi-cibles (Dazzling Gleam, Heat Wave, Earthquake) ; Méga-Évolution.

### RB-ENC-021 — Trainer Rival Lilycove (variante Blaziken)

- **Lieu / split / cap :** Lilycove / Tate & Liza Split ; cap publié 73 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Garchomp Lv 72 — Rough Skin ; Yache Berry ; Naive ; Earthquake, Dual Chop, Fire Blast, Stealth Rock.
  2. Machamp Lv 72 — No Guard ; Leftovers ; Jolly ; Dynamic Punch, Stone Edge, Knock Off, Substitute.
  3. Weavile Lv 72 — Inner Focus ; Life Orb ; Jolly ; Knock Off, Ice Shard, Pursuit, Triple Axel.
  4. Melmetal Lv 72 — Iron Fist ; Assault Vest ; Careful ; Double Iron Bash, Body Press, Ice Punch, Thunder Punch.
  5. Articuno-Galar Lv 73 — Competitive ; Lum Berry ; Timid ; Hurricane, Freezing Glare, Calm Mind, Recover.
  6. Blaziken-Mega Lv 73 — Speed Boost ; Blazikenite ; Jolly ; Close Combat, Flare Blitz, Knock Off, Swords Dance.
- **Branches potentielles :** hazards ; priorités (Ice Shard) ; multi-coups (Dual Chop, Triple Axel, Double Iron Bash) ; No Guard/Dynamic Punch ; Pursuit ; setup Calm Mind/Swords Dance ; Recover ; Competitive ; Méga-Évolution.

### RB-ENC-022 — Trainer Rival Lilycove (variante Swampert)

- **Lieu / split / cap :** Lilycove / Tate & Liza Split ; cap publié 73 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Garchomp Lv 72 — Rough Skin ; Yache Berry ; Naive ; Earthquake, Dual Chop, Fire Blast, Stealth Rock.
  2. Alakazam Lv 72 — Inner Focus ; Focus Sash ; Timid ; Psychic, Dazzling Gleam, Shadow Ball, Nasty Plot.
  3. Weavile Lv 72 — Inner Focus ; Life Orb ; Jolly ; Knock Off, Ice Shard, Pursuit, Triple Axel.
  4. Melmetal Lv 72 — Iron Fist ; Assault Vest ; Careful ; Double Iron Bash, Body Press, Ice Punch, Thunder Punch.
  5. Zapdos-Galar Lv 73 — Defiant ; Iapapa Berry ; Jolly ; Brave Bird, Thunderous Kick, Throat Chop, Bulk Up.
  6. Swampert-Mega Lv 73 — Swift Swim ; Swampertite ; Jolly ; Earthquake, Liquidation, Ice Punch, Power-Up Punch.
- **Branches potentielles :** hazards ; priorités (Ice Shard) ; multi-coups (Dual Chop, Triple Axel, Double Iron Bash) ; setup Nasty Plot/Bulk Up/Power-Up Punch ; Defiant ; Méga-Évolution ; répétition de noyau d'équipe à comparer sans fusionner les branches.

### RB-ENC-023 — Aqua Leader Archie (Mt. Pyre)

- **Lieu / split / cap :** Mt. Pyre / Tate & Liza Split ; cap publié 76 ; marqueurs Tag Battle et Boss explicites.
- **Format :** Tag Battle — SOURCE_VERIFIED comme étiquette de rencontre. La source ne décrit pas la répartition des colonnes entre côtés ni le détail du runtime partenaire ; ne pas remplacer cette donnée par une hypothèse sur le scheduler.
- **Équipe publiée sur la ligne Archie :**
  1. Urshifu-Rapid-Strike Lv 76 — Unseen Fist ; Lum Berry ; Adamant ; Close Combat, Surging Strikes, Poison Jab, Detect.
  2. Hydreigon Lv 76 — Levitate ; Dragon Gem ; Modest ; Dragon Pulse, Dark Pulse, Aura Sphere, Roost.
  3. Rotom-Frost Lv 75 — Levitate ; Leftovers ; Modest ; Blizzard, Thunderbolt, Light Screen, Reflect.
  4. Dragalge Lv 75 — Adaptability ; Black Sludge ; Timid ; Dragon Pulse, Sludge Bomb, Focus Blast, Protect.
  5. Stakataka Lv 76 — Beast Boost ; Assault Vest ; Careful ; Heavy Slam, Stone Edge, High Horsepower, Body Press.
  6. Sharpedo-Mega Lv 77 — Strong Jaw ; Sharpedonite ; Adamant ; Waterfall, Crunch, Close Combat, Ice Fang.
- **Branches potentielles :** multi-coups Surging Strikes ; Detect/Protect ; écrans ; Dragon Gem ; soin Roost ; Assault Vest ; Méga-Évolution ; interactions du combat tag et du partenaire.
- **Limite de la source :** la fiche partenaire Chelle suit immédiatement la ligne Archie ; Atlas précise que les colonnes ne sont pas ventilées par côté.

### RB-ENC-024 — Trainer Chelle (partenaire tag, Mt. Pyre)

- **Lieu / split / cap :** Mt. Pyre / Tate & Liza Split ; cap publié 76 ; étiquette Tag Partner explicite.
- **Rôle :** ligne partenaire tag associée à Archie, même cap. À conserver comme fiche partenaire distincte, non fusionnée à l'équipe Archie.
- **Équipe publiée :**
  1. Delcatty Lv 75 — Normalize ; Silk Scarf ; Jolly ; Last Resort, Fake Out.
  2. Rhyperior Lv 76 — Solid Rock ; Iapapa Berry ; Careful ; Stone Edge, High Horsepower, Avalanche, Protect.
  3. Venusaur-Mega Lv 77 — Thick Fat ; Venusaurite ; Relaxed ; Sludge Bomb, Giga Drain, Stomping Tantrum, Sleep Powder.
- **Branches potentielles :** Fake Out ; Last Resort ; Protect ; attaque potentiellement multi-cibles (Avalanche selon la mécanique applicable) ; sommeil ; soin par Giga Drain ; Méga-Évolution.
- **Inconnus :** actions conjointes, répartition des Pokémon entre côtés, ordre d'activation, ciblage allié/adverse et comportement du partenaire contrôlé par l'IA.

## 16. Résultat comparatif de la sixième tranche

1. Les trois variantes Rival Lilycove sont des cartes séparées, sans marqueur [Double] ni [Tag Battle] ; leur format reste UNKNOWN malgré certains moves potentiellement multi-cibles.
2. Archie porte explicitement [Tag Battle] et Chelle [Tag Partner] sur la ligne qui suit. Le registre distingue la rencontre principale de la ligne partenaire ; il ne fusionne pas leurs équipes et n'invente pas la distribution des colonnes par côté.
3. Le groupe apporte des cas de couverture pour multi-coups, priorité, hazards, setup, protection, écrans, soin, statut sommeil, capacités réactives et Méga-Évolution.
4. Le registre atteint vingt-quatre cartes Boss/partenaire détaillées ; il reste très partiel face aux 436 noms indexés annoncés par l'Atlas.


## 17. Fiches de rencontre — septième tranche

### RB-ENC-025 — Magma Leader Maxie (Magma Hideout)

- **Lieu / split / cap :** Magma Hideout / Tate & Liza Split ; cap publié 79 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Groudon Lv 80 — Drought ; Iapapa Berry ; Adamant ; Precipice Blades, Stone Edge, Heat Crash, Rock Polish.
  2. Tangrowth Lv 78 — Chlorophyll ; Life Orb ; Timid ; Solar Beam, Hidden Power Ice, Weather Ball, Sleep Powder.
  3. Garchomp Lv 78 — Rough Skin ; Rocky Helmet ; Jolly ; Earthquake, Scale Shot, Stone Edge, Swords Dance.
  4. Naganadel Lv 79 — Beast Boost ; Choice Scarf ; Modest ; Sludge Wave, Dragon Pulse, Flamethrower, U-turn.
  5. Mew Lv 79 — Synchronize ; Lum Berry ; Jolly ; Psychic Fangs, Flare Blitz, Dragon Dance, Soft-Boiled.
  6. Houndoom-Mega Lv 80 — Solar Power ; Houndoominite ; Timid ; Flamethrower, Dark Pulse, Solar Beam, Destiny Bond.
- **Branches potentielles :** Drought/Chlorophyll/Solar Beam/Weather Ball ; Precipice Blades et Earthquake ; Sleep Powder ; Choice Scarf et U-turn ; Scale Shot ; setup Rock Polish/Swords Dance/Dragon Dance ; soin Soft-Boiled ; Destiny Bond ; Méga-Évolution.
- **Inconnus :** format ; priorisation météo ; ordre et cumul des boosts ; déclenchement Méga ; choix de cible pour les attaques potentiellement multi-cibles.

### RB-ENC-026 — Aqua Admin Matt (Aqua Hideout)

- **Lieu / split / cap :** Aqua Hideout / Tate & Liza Split ; cap publié 81 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Mamoswine Lv 80 — Oblivious ; Focus Sash ; Jolly ; Earthquake, Icicle Crash, Ice Shard, Stealth Rock.
  2. Dracovish Lv 80 — Strong Jaw ; Choice Scarf ; Jolly ; Fishious Rend.
  3. Dragapult Lv 81 — Clear Body ; Dragon Gem ; Naive ; Shadow Ball, Dragon Darts, Fire Blast, Hydro Pump.
  4. Kartana Lv 81 — Beast Boost ; Life Orb ; Jolly ; Leaf Blade, Smart Strike, Sacred Sword, Night Slash.
  5. Raikou Lv 82 — Inner Focus ; Water Gem ; Timid ; Thunderbolt, Scald, Signal Beam, Calm Mind.
  6. Gyarados-Mega Lv 82 — Mold Breaker ; Gyaradosite ; Jolly ; Crunch, Waterfall, Earthquake, Dragon Dance.
- **Branches potentielles :** priorité Ice Shard ; hazards ; Choice Scarf/Strong Jaw/Fishious Rend ; multi-coups Dragon Darts ; Dragon Gem et Water Gem ; setup Calm Mind/Dragon Dance ; Méga-Évolution ; interactions Choice lock et sélection d'attaque.
- **Inconnus :** format ; calcul de Fishious Rend selon état de cible ; priorité relative entre objet, vitesse et scheduler ; déclenchement Méga.

### RB-ENC-027 — Leader Tate

- **Lieu / split / cap :** Mossdeep Gym / Tate & Liza Split ; cap publié 85 ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte individuelle ; UNKNOWN.
- **Équipe publiée :**
  1. Azelf Lv 84 — Levitate ; Focus Sash ; Naive ; Future Sight, Explosion, Knock Off, Stealth Rock.
  2. Latios-Mega Lv 85 — Levitate ; Latiosite ; Hasty ; Draco Meteor, Zen Headbutt, Earthquake, Dragon Dance.
  3. Zoroark Lv 86 — Illusion ; Dark Gem ; Hasty ; Night Daze, Pursuit, Sludge Bomb, Aura Sphere.
  4. Hoopa Lv 86 — Magician ; Leftovers ; Timid ; Hyperspace Hole, Shadow Ball, Aura Sphere, Substitute.
- **Branches potentielles :** Future Sight différé ; Explosion/sacrifice ; Focus Sash ; hazards ; Illusion ; Pursuit ; Substitute ; setup Dragon Dance ; Méga-Évolution.
- **Inconnus :** format de cette carte ; interaction entre Future Sight et le scheduler ; ordre des effets d'Explosion ; conditions de révélation Illusion.

### RB-ENC-028 — Leader Liza

- **Lieu / split / cap :** Mossdeep Gym / Tate & Liza Split ; cap publié 85 ; étiquette Boss.
- **Format :** non explicitement indiqué sur la carte individuelle ; UNKNOWN.
- **Équipe publiée :**
  1. Tapu Lele Lv 85 — Psychic Surge ; Assault Vest ; Timid ; Moonblast, Psychic, Draining Kiss, Nature's Madness.
  2. Latias Lv 85 — Levitate ; Soul Dew ; Timid ; Dragon Pulse, Aura Sphere, Mystical Fire, Calm Mind.
  3. Metagross-Mega Lv 85 — Tough Claws ; Metagrossite ; Jolly ; Meteor Mash, Zen Headbutt, Earthquake, Pursuit.
  4. Hoopa-Unbound Lv 86 — Magician ; Focus Sash ; Hasty ; Hyperspace Fury, Zen Headbutt, Expanding Force, Aura Sphere.
- **Branches potentielles :** Psychic Surge/Expanding Force ; Draining Kiss ; Nature's Madness ; Assault Vest ; Soul Dew ; Calm Mind ; Pursuit ; Méga-Évolution ; Focus Sash ; Magician.
- **Inconnus :** format ; coexistence des champs Psychic Terrain et Expanding Force ; règles de changement de forme de Hoopa si applicables ; ordre de sélection et cibles.

### RB-ENC-029 — Magma Leader Maxie & Magma Admin Tabitha (Mossdeep Space Center)

- **Lieu / split / cap :** Mossdeep Space Center / Juan Split ; cap publié 89 ; marqueurs **Tag Battle** et **Boss** explicites.
- **Format :** Tag Battle — SOURCE_VERIFIED comme étiquette de rencontre. La source précise que cette rencontre ne constitue pas une ligne de cap distincte et que la prochaine ligne de cap après Tate/Liza est Archie Seafloor Cavern.
- **Équipe publiée sur la ligne Boss :**
  1. Landorus Lv 88 — Sheer Force ; Life Orb ; Timid ; Earth Power, Psychic, Weather Ball, Protect.
  2. Heatran Lv 88 — Flash Fire ; Air Balloon ; Timid ; Magma Storm, Heat Wave, Flash Cannon, Earth Power.
  3. Garchomp-Mega Lv 89 — Sand Force ; Garchompite ; Jolly ; High Horsepower, Scale Shot, Stone Edge, Protect.
  4. Tyranitar-Mega Lv 89 — Sand Stream ; Tyranitarite ; Adamant ; Crunch, Low Kick, Heavy Slam, Taunt.
  5. Ferrothorn Lv 88 — Iron Barbs ; Rocky Helmet ; Impish ; Power Whip, Body Press, Knock Off, Leech Seed.
  6. Moltres Lv 88 — Flame Body ; Fire Gem ; Timid ; Burn Up, Hurricane, Detect, Tailwind.
- **Branches potentielles :** Protect/Detect ; Heat Wave ; météo et Sand Stream/Sand Force ; Air Balloon ; Scale Shot ; Taunt ; Leech Seed ; Tailwind ; Gemmes ; deux Méga-Évolutions listées sur la même ligne ; coordination tag.
- **Inconnus :** répartition des Pokémon entre Maxie et Tabitha ; rôle runtime de chaque côté ; scheduler ; règles de double Méga affichée dans la même ligne ; cibles alliées et adverses.

### RB-ENC-030 — Trainer Steven (partenaire tag, Mossdeep Space Center)

- **Lieu / split / cap :** Mossdeep Space Center / Juan Split ; cap publié 89 ; étiquette Tag Partner explicite.
- **Rôle :** ligne partenaire tag associée à la rencontre Maxie & Tabitha, même cap. Fiche distincte.
- **Équipe publiée :**
  1. Dialga Lv 90 — Telepathy ; Dragon Gem ; Quiet ; Dragon Pulse, Flamethrower, Aura Sphere, Trick Room.
  2. Metagross Lv 89 — Clear Body ; Life Orb ; Brave ; Meteor Mash, Hammer Arm, Ice Punch, Trick Room.
  3. Steelix-Mega Lv 90 — Sand Force ; Steelixite ; Brave ; High Horsepower, Heavy Slam, Body Press, Rock Slide.
- **Branches potentielles :** Telepathy et coordination partenaire ; Trick Room ; Dragon Gem ; Life Orb ; Hammer Arm ; Rock Slide ; Méga-Évolution ; interactions de vitesse inversée.
- **Inconnus :** mapping des côtés ; si et comment Steven est contrôlé par l'IA ou par script ; priorité d'activation de Trick Room ; séquencement partenaire ; cibles et coordination.

## 18. Résultat comparatif de la septième tranche

1. Maxie Magma Hideout et Matt Aqua Hideout ajoutent météo, vitesse, hazards, priorités, attaques à condition de dégâts, choix d'attaque et Méga-Évolution.
2. Tate et Liza sont deux cartes individuelles Boss distinctes. Le split partagé ne prouve pas leur format individuel ; chacun reste UNKNOWN.
3. Maxie & Tabitha est explicitement Tag Battle ; Steven est explicitement Tag Partner. Comme à Mt. Pyre, la relation tag ne révèle pas la répartition des Pokémon entre côtés ni l'orchestration.
4. Le registre atteint trente fiches Boss/partenaire détaillées sur 436 noms indexés annoncés ; l'extraction reste partielle.


## 19. Fiches de rencontre — huitième tranche

### RB-ENC-031 — Aqua Leader Archie (Seafloor Cavern)

- **Lieu / split / cap :** Seafloor Cavern / Juan Split ; cap publié 89 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Kyogre Lv 90 — Drizzle ; Custap Berry ; Hasty ; Origin Pulse, Liquidation, Thunder, Ice Beam.
  2. Overqwil Lv 89 — Swift Swim ; Life Orb ; Adamant ; Gunk Shot, Throat Chop, Waterfall, Swords Dance.
  3. Serperior Lv 89 — Contrary ; Leftovers ; Timid ; Leaf Storm, Glare, Leech Seed, Substitute.
  4. Aegislash Lv 89 — Stance Change ; Weakness Policy ; Timid ; Flash Cannon, Shadow Ball, Autotomize, King's Shield.
  5. Zapdos Lv 90 — Static ; Iapapa Berry ; Timid ; Hurricane, Thunder, Weather Ball, Roost.
  6. Swampert-Mega Lv 90 — Swift Swim ; Swampertite ; Jolly ; Earthquake, Liquidation, Ice Punch, Power-Up Punch.
- **Branches potentielles :** Drizzle/Swift Swim/Weather Ball/Thunder/Hurricane ; Origin Pulse potentiellement multi-cible ; setup Swords Dance/Autotomize/Power-Up Punch ; Glare/Leech Seed/Substitute ; King's Shield ; Weakness Policy ; Roost ; Méga-Évolution.
- **Inconnus :** format ; priorisation météo ; décisions de setup ; ciblage des attaques de zone ; déclenchement Méga.

### RB-ENC-032 — Leader Juan

- **Lieu / split / cap :** Sootopolis Gym / Juan Split ; cap publié 91 ; marqueurs **Double** et **Boss** explicites.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe publiée :**
  1. Sneasler Lv 91 — Poison Touch ; Focus Sash ; Jolly ; Close Combat, Poison Jab, Icy Wind, Fake Out.
  2. Glalie-Mega Lv 93 — Refrigerate ; Glalitite ; Hasty ; Blizzard, Freeze-Dry, Return, Protect.
  3. Keldeo Lv 92 — Justified ; Lum Berry ; Timid ; Hydro Pump, Secret Sword, Muddy Water, Coaching.
  4. Salamence Lv 91 — Intimidate ; Yache Berry ; Hasty ; Dragon Rush, Dual Wingbeat, Fire Blast, Tailwind.
  5. Basculegion Lv 92 — Adaptability ; Water Gem ; Jolly ; Aqua Tail, Spirit Shackle, Aqua Jet, Protect.
  6. Glastrier Lv 92 — Chilling Neigh ; Assault Vest ; Jolly ; Glacial Lance, High Horsepower, Body Press, Facade.
- **Branches potentiellement pertinentes :** coordination double ; Fake Out ; Icy Wind et Tailwind ; Coaching ; Protect ; Muddy Water/Blizzard/Glacial Lance ; Intimidate ; Aqua Jet ; Focus Sash ; Water Gem ; Méga-Évolution ; arbitrage entre soutien, contrôle de vitesse et dégâts.
- **Inconnus :** choix de partenaire et de cible ; règles de spread et de réduction ; ordre d'activation des effets ; politique runtime de Coaching.

### RB-ENC-033 — Winstrate Vito (Victory Road)

- **Lieu / split / cap :** Victory Road / Victory Road Split ; cap publié 95 ; étiquette Boss.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Indeedee Lv 96 — Psychic Surge ; Focus Sash ; Timid ; Future Sight, Expanding Force, Dazzling Gleam, Mystical Fire.
  2. Aggron Lv 95 — Sturdy ; Custap Berry ; Brave ; Stone Edge, Heavy Slam, Metal Burst, Stealth Rock.
  3. Pheromosa Lv 96 — Beast Boost ; Life Orb ; Naive ; Close Combat, Bug Buzz, Ice Beam, Throat Chop.
  4. Cloyster Lv 95 — Overcoat ; Focus Sash ; Naive ; Hydro Pump, Freeze-Dry, Explosion, Shell Smash.
  5. Hawlucha Lv 95 — Unburden ; Psychic Seed ; Adamant ; Close Combat, Acrobatics, Stone Edge, Swords Dance.
  6. Alakazam-Mega Lv 97 — Trace ; Alakazite ; Timid ; Expanding Force, Dazzling Gleam, Shadow Ball, Substitute.
- **Branches potentiellement pertinentes :** Psychic Surge/Expanding Force ; Future Sight différé ; Dazzling Gleam ; Focus Sash ; Sturdy/Custap/Metal Burst ; Explosion ; Shell Smash ; Unburden/Psychic Seed/Acrobatics ; setup Swords Dance ; Beast Boost ; Méga-Évolution.
- **Inconnus :** format ; priorisation Psychic Terrain et Future Sight ; conditions d'activation Unburden ; ordre de résolution Explosion/Metal Burst ; choix setup/attaque.

## 20. Résultat comparatif de la huitième tranche

1. Archie Seafloor Cavern ajoute météo/pluie, Swift Swim, attaques de zone, statut, hazards de tempo, setup, King's Shield, Weakness Policy et Méga-Évolution ; format UNKNOWN.
2. Juan est explicitement [Double] + [Boss] : format Double SOURCE_VERIFIED. Son équipe apporte Fake Out, Icy Wind, Tailwind, Coaching, Protect, Intimidate, Aqua Jet, attaques de zone et contrôle de vitesse.
3. Vito Victory Road apporte Psychic Terrain/Expanding Force, Future Sight, Sturdy/Custap/Metal Burst, Explosion, Shell Smash, Unburden/Psychic Seed et Méga-Évolution ; format UNKNOWN.
4. Le registre atteint trente-trois fiches Boss/partenaire détaillées. L'extraction reste partielle face aux 436 noms indexés annoncés ; les niveaux individuels peuvent dépasser le cap de la rencontre, et les deux colonnes doivent rester distinctes.


## 21. Fiches de rencontre — neuvième tranche : Ligue Pokémon (Elite Four)

La source présente deux cartes distinctes par membre (une carte standard et une carte explicitement Double). Les cartes standard sans marqueur de format restent UNKNOWN ; les secondes sont Double SOURCE_VERIFIED. Le cap en vigueur est 99, hérité du Champion Wallace : les membres du Conseil ne constituent pas de lignes séparées dans la liste des caps.

### RB-ENC-034 — Elite Four Sidney (carte standard)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Elite Four, sans marqueur de format.
- **Format :** UNKNOWN.
- **Équipe :**
  1. Greninja Lv99 — Protean ; Focus Sash ; Timid ; Dark Pulse, Scald, Spikes, Toxic Spikes.
  2. Necrozma Lv99 — Prism Armor ; Leftovers ; Naive ; Photon Geyser, Heat Wave, Knock Off, Stealth Rock.
  3. Nidoking Lv99 — Sheer Force ; Life Orb ; Timid ; Sludge Wave, Earth Power, Ice Beam, Dark Pulse.
  4. Urshifu Lv100 — Unseen Fist ; Roseli Berry ; Jolly ; Close Combat, Wicked Blow, Sucker Punch, Swords Dance.
  5. Yveltal Lv100 — Dark Aura ; Dread Plate ; Timid ; Dark Pulse, Oblivion Wing, Heat Wave, Roost.
  6. Gyarados-Mega Lv100 — Mold Breaker ; Gyaradosite ; Jolly ; Waterfall, Crunch, Earthquake, Dragon Dance.
- **Couverture :** hazards (Spikes, Toxic Spikes, Stealth Rock), priorité Sucker Punch, setup Swords Dance/Dragon Dance, soin Roost, attaques potentiellement multi-cibles Heat Wave/Sludge Wave, Méga-Évolution.

### RB-ENC-035 — Elite Four Sidney (Double)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Double explicite.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe :**
  1. Incineroar Lv99 — Intimidate ; Iapapa Berry ; Jolly ; Flare Blitz, Knock Off, Fire Spin, Fake Out.
  2. Articuno-Galar Lv99 — Competitive ; Lum Berry ; Timid ; Hurricane, Freezing Glare, Hypnosis, Tailwind.
  3. Overqwil Lv99 — Intimidate ; Assault Vest ; Jolly ; Gunk Shot, Crunch, Fell Stinger, Icy Wind.
  4. Urshifu Lv100 — Unseen Fist ; Focus Sash ; Jolly ; Close Combat, Wicked Blow, Reversal, Detect.
  5. Darkrai Lv100 — Bad Dreams ; Life Orb ; Timid ; Dark Pulse, Sludge Bomb, Aura Sphere, Dark Void.
  6. Gyarados-Mega Lv100 — Mold Breaker ; Gyaradosite ; Jolly ; Waterfall, Power Whip, Lash Out, Icy Wind.
- **Couverture :** Intimidate, Fake Out, Hypnosis/Dark Void, Tailwind/Icy Wind, Competitive, Fell Stinger, Detect, Reversal, Méga-Évolution et synergies de vitesse/soutien.

### RB-ENC-036 — Elite Four Phoebe (carte standard)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Elite Four, sans marqueur de format.
- **Format :** UNKNOWN.
- **Équipe :**
  1. Crobat Lv99 — Inner Focus ; Flying Gem ; Jolly ; Acrobatics, Super Fang, Hypnosis, Roost.
  2. Zoroark-Hisui Lv100 — Illusion ; Life Orb ; Hasty ; Shadow Ball, Flamethrower, U-turn, Grass Knot.
  3. Gothitelle Lv99 — Shadow Tag ; Assault Vest ; Timid ; Psychic, Thunderbolt, Dazzling Gleam, Shadow Ball.
  4. Lunala Lv100 — Shadow Shield ; Power Herb ; Timid ; Moongeist Beam, Meteor Beam, Moonblast, Roost.
  5. Marshadow Lv100 — Technician ; Lum Berry ; Jolly ; Close Combat, Shadow Sneak, Knock Off, Bulk Up.
  6. Gengar-Mega Lv100 — Shadow Tag ; Gengarite ; Timid ; Sludge Wave, Shadow Ball, Focus Blast, Destiny Bond.
- **Couverture :** Illusion, Shadow Tag, Flying Gem/Acrobatics, Super Fang, Hypnosis, U-turn, Power Herb/Meteor Beam, priorité Shadow Sneak, setup Bulk Up, Destiny Bond et Méga-Évolution.

### RB-ENC-037 — Elite Four Phoebe (Double)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Double explicite.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe :**
  1. Decidueye-Hisui Lv99 — Scrappy ; Focus Sash ; Jolly ; Close Combat, Leaf Blade, Knock Off, Tailwind.
  2. Chandelure Lv100 — Shadow Tag ; Kasib Berry ; Timid ; Fire Blast, Heat Wave, Shadow Ball, Protect.
  3. Blastoise Lv99 — Torrent ; Iapapa Berry ; Timid ; Muddy Water, Focus Blast, Follow Me, Fake Out.
  4. Lunala Lv100 — Shadow Shield ; Power Herb ; Timid ; Moongeist Beam, Meteor Beam, Dazzling Gleam, Tailwind.
  5. Giratina-Origin Lv100 — Levitate ; Griseous Orb ; Naive ; Poltergeist, Dragon Pulse, Shadow Sneak, Flamethrower.
  6. Gengar-Mega Lv100 — Shadow Tag ; Gengarite ; Timid ; Sludge Wave, Shadow Ball, Focus Blast, Protect.
- **Couverture :** Follow Me, Fake Out, Protect, Tailwind, attaques de zone, Shadow Tag, Power Herb/Meteor Beam, priorité Shadow Sneak et Méga-Évolution.

### RB-ENC-038 — Elite Four Glacia (carte standard)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Elite Four, sans marqueur de format.
- **Format :** UNKNOWN.
- **Équipe :**
  1. Mamoswine Lv100 — Oblivious ; Focus Sash ; Jolly ; Earthquake, Icicle Crash, Stone Edge, Stealth Rock.
  2. Abomasnow-Mega Lv100 — Snow Warning ; Abomasite ; Modest ; Blizzard, Giga Drain, Focus Blast, Aurora Veil.
  3. Arctovish Lv100 — Slush Rush ; Ice Gem ; Naive ; Fishious Rend, Blizzard, Icicle Crash, Whirlpool.
  4. Enamorus-T Lv99 — Overcoat ; Leftovers ; Bold ; Moonblast, Mystical Fire, Calm Mind, Rest.
  5. Kyurem-White Lv100 — Turboblaze ; Assault Vest ; Timid ; Dragon Pulse, Ice Beam, Fusion Flare, Earth Power.
  6. Calyrex-Ice Lv100 — As One (Glastrier) ; Custap Berry ; Jolly ; Glacial Lance, High Horsepower, Substitute, Swords Dance.
- **Couverture :** Snow Warning/Slush Rush/Blizzard, Aurora Veil, Fishious Rend, Whirlpool, setup Calm Mind/Swords Dance, Rest, Substitute, Custap Berry et Méga-Évolution.

### RB-ENC-039 — Elite Four Glacia (Double)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Double explicite.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe :**
  1. Magearna Lv100 — Soul-Heart ; Occa Berry ; Quiet ; Flash Cannon, Dazzling Gleam, Encore, Trick Room.
  2. Crabominable Lv100 — Hyper Cutter ; Focus Sash ; Brave ; Close Combat, Ice Hammer, Reversal, Crabhammer.
  3. Abomasnow-Mega Lv100 — Snow Warning ; Abomasite ; Quiet ; Blizzard, Giga Drain, Earth Power, Aurora Veil.
  4. Porygon2 Lv99 — Download ; Eviolite ; Quiet ; Tri Attack, Blizzard, Psychic, Trick Room.
  5. Calyrex-Ice Lv100 — As One (Glastrier) ; Ice Gem ; Brave ; Glacial Lance, Zen Headbutt, Close Combat, Trick Room.
  6. Kyurem-Black Lv100 — Teravolt ; Room Service ; Brave ; Draco Meteor, Icicle Spear, Fusion Bolt, Stone Edge.
- **Couverture :** Trick Room sur trois membres, Room Service, Encore, attaques spread Blizzard/Dazzling Gleam/Glacial Lance, Reversal, Aurora Veil et Méga-Évolution.

### RB-ENC-040 — Elite Four Drake (carte standard)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Elite Four, sans marqueur de format.
- **Format :** UNKNOWN.
- **Équipe :**
  1. Dragapult Lv100 — Clear Body ; Life Orb ; Naive ; Dragon Darts, Shadow Ball, Fire Blast, Steel Wing.
  2. Crawdaunt Lv100 — Adaptability ; Focus Sash ; Jolly ; Crabhammer, Lash Out, Close Combat, Dragon Dance.
  3. Zygarde Lv100 — Power Construct ; Haban Berry ; Jolly ; Thousand Arrows, Dragon Claw, Coil, Glare.
  4. Suicune Lv100 — Pressure ; Leftovers ; Timid ; Scald, Ice Beam, Calm Mind, Substitute.
  5. Reshiram Lv100 — Turboblaze ; Lum Berry ; Timid ; Blue Flare, Dragon Pulse, Earth Power, Roost.
  6. Salamence-Mega Lv100 — Aerilate ; Salamencite ; Jolly ; Return, Earthquake, Dragon Dance, Roost.
- **Couverture :** Dragon Darts, setup Dragon Dance/Coil/Calm Mind, Glare, Substitute, soin Roost, Power Construct, attaques potentiellement multi-cibles Thousand Arrows/Earthquake et Méga-Évolution.

### RB-ENC-041 — Elite Four Drake (Double)

- **Lieu / cap :** Pokémon League ; cap 99 ; marqueur Double explicite.
- **Format :** Double — SOURCE_VERIFIED.
- **Équipe :**
  1. Dragapult Lv100 — Clear Body ; Focus Sash ; Naive ; Dragon Darts, Shadow Ball, Light Screen, Reflect.
  2. Suicune Lv100 — Inner Focus ; Leftovers ; Bold ; Scald, Snarl, Calm Mind, Tailwind.
  3. Zygarde Lv100 — Power Construct ; Leftovers ; Careful ; Thousand Waves, Breaking Swipe, Extreme Speed, Coil.
  4. Charizard Lv100 — Blaze ; Life Orb ; Timid ; Heat Wave, Hurricane, Aura Sphere, Tailwind.
  5. Zekrom Lv100 — Teravolt ; White Herb ; Hasty ; Draco Meteor, Bolt Strike, Scale Shot, Protect.
  6. Salamence-Mega Lv100 — Aerilate ; Salamencite ; Timid ; Dragon Pulse, Hyper Voice, Flamethrower, Tailwind.
- **Couverture :** écrans, Tailwind, Snarl, Calm Mind, Thousand Waves, Breaking Swipe, Extreme Speed, Heat Wave/Hyper Voice, Protect, White Herb/Draco Meteor et Méga-Évolution.

## 22. Résultat comparatif de la neuvième tranche

1. Huit fiches Ligue ajoutées : quatre cartes standard et quatre cartes Double, pour Sidney, Phoebe, Glacia et Drake.
2. Les quatre cartes standard restent UNKNOWN ; les quatre cartes explicitement Double sont SOURCE_VERIFIED. Il ne faut pas généraliser le format Double à la carte standard du même membre.
3. Les équipes de Ligue sont toutes cap 99, mais plusieurs membres atteignent le niveau 100. Le cap reste une valeur distincte des niveaux individuels.
4. Couverture importante ajoutée : hazards, weather/snow, Trick Room, Follow Me, Fake Out, Tailwind, écrans, contrôle de vitesse, Shadow Tag, Illusion, statuts, multi-coups, priorités, setup, objets conditionnels, attaques de zone et Méga-Évolution.
5. Le registre atteint quarante-et-une fiches Boss/partenaire détaillées. Champion Wallace reste à enregistrer.


## 23. Fiche de rencontre — Champion Wallace

### RB-ENC-042 — Champion Wallace

- **Lieu / cap :** Pokémon League ; cap 99 ; étiquette Champion.
- **Format :** non explicitement indiqué ; UNKNOWN.
- **Équipe publiée :**
  1. Kyogre-Primal Lv100 — Primordial Sea ; Blue Orb ; Hasty ; Origin Pulse, Liquidation, Thunder, Ice Beam.
  2. Barraskewda Lv100 — Swift Swim ; Choice Band ; Adamant ; Liquidation, Flip Turn.
  3. Goodra-Hisui Lv100 — Shell Armor ; Leftovers ; Relaxed ; Heavy Slam, Aqua Tail, Curse, Rest.
  4. Palkia Lv100 — Pressure ; Scope Lens ; Timid ; Draco Meteor, Hydro Pump, Earth Power, Focus Energy.
  5. Manaphy Lv100 — Hydration ; Leftovers ; Timid ; Scald, Energy Ball, Ice Beam, Tail Glow.
  6. Swampert-Mega Lv100 — Swift Swim ; Swampertite ; Jolly ; Earthquake, Liquidation, Stone Edge, Ice Punch.
- **Branches potentiellement pertinentes :** Primordial Sea/Swift Swim/Hydration ; Origin Pulse et Earthquake potentiellement multi-cibles ; Choice Band/Flip Turn ; Curse/Rest ; Scope Lens/Focus Energy ; Tail Glow ; Méga-Évolution ; interactions entre météo primordiale, pluie, vitesse et attaques Eau.
- **Inconnus :** format ; ordre de priorité entre météo primordiale et météo secondaire ; calculs et choix de cibles des attaques multi-cibles ; stratégie de setup/soin ; activation Méga et politique de switch.

## 24. Résultat comparatif — clôture de l'index des cartes Boss

1. Le registre atteint quarante-deux fiches Boss/partenaire, couvrant les cartes publiées dans l'Atlas : combats Boss initiaux, variantes Rival, partenaires Tag et cartes Elite Four standard/Double, jusqu'au Champion Wallace.
2. Le nombre de 436 correspond à l'index global des noms de dresseurs/fights, pas au nombre de cartes Boss détaillées. Le registre Boss n'a pas vocation à transcrire les 436 combats ordinaires.
3. Wallace est cap 99, mais ses six Pokémon sont niveau 100 ; cette différence est explicitement confirmée par la source et conservée.
4. Le format de Wallace reste UNKNOWN, sans marqueur Double explicite.
5. La couverture des cartes Boss est désormais transcrite, mais le profil runtime de l'IA n'est pas validé : les formules, le scheduler, le RNG, les priorités, les cibles, les seuils et les règles de cumul demeurent des questions distinctes à résoudre.

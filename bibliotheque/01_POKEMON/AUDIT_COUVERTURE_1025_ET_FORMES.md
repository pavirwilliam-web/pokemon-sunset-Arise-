# Audit de couverture du Pokédex national 001–1025 et des formes

Date : 22 décembre 2026  
Branche auditée : `main`  
Commit audité : `b165f7ecbf5b3b195ea792fa175d444f1df7c8de`

## Règle stricte de disponibilité

Une espèce ou forme n'est considérée comme disponible que si le dépôt contient :
1. GIF de combat face avant normal ;
2. GIF de combat face arrière normal ;
3. GIF de combat shiny face avant ;
4. GIF de combat shiny face arrière ;
5. overworld normal multi-directions ;
6. overworld shiny multi-directions ;
7. sprite équipe/PC normal ;
8. cri OGG.

Le sprite PC shiny est un bonus et n'est pas une condition de cette règle. La présence des fichiers ne prouve pas leur validation visuelle individuelle, leur animation en jeu, ni leur disponibilité dans le scénario.

## Résultat espèces de base 001–1025

Le contrôle des chemins dans l'arbre Git de `main` confirme :
- 001–905 : les 905 espèces précédemment auditées ont leurs huit éléments attendus selon le croisement de référence PokéSprite Gen 8.
- 906–1025 : les 120 espèces ont les deux planches overworld (normal et shiny) et le cri OGG.
- Les 120 espèces 906–1025 n'ont pas de sprite PC/équipe normal dans le dossier PokéSprite Gen 8. Elles échouent donc toutes à la règle stricte, même si plusieurs autres ressources sont présentes.
- 106 des 120 espèces 906–1025 ont les quatre GIF de combat attendus.
- 14 espèces 906–1025 n'ont aucun des quatre GIF de combat attendus sous leur identifiant numérique.

### Liste des 120 espèces 906–1025 sans sprite PC/équipe normal

906 Sprigatito ; 907 Floragato ; 908 Meowscarada ; 909 Fuecoco ; 910 Crocalor ; 911 Skeledirge ; 912 Quaxly ; 913 Quaxwell ; 914 Quaquaval ; 915 Lechonk ; 916 Oinkologne ; 917 Tarountula ; 918 Spidops ; 919 Nymble ; 920 Lokix ; 921 Pawmi ; 922 Pawmo ; 923 Pawmot ; 924 Tandemaus ; 925 Maushold ; 926 Fidough ; 927 Dachsbun ; 928 Smoliv ; 929 Dolliv ; 930 Arboliva ; 931 Squawkabilly ; 932 Nacli ; 933 Naclstack ; 934 Garganacl ; 935 Charcadet ; 936 Armarouge ; 937 Ceruledge ; 938 Tadbulb ; 939 Bellibolt ; 940 Wattrel ; 941 Kilowattrel ; 942 Maschiff ; 943 Mabosstiff ; 944 Shroodle ; 945 Grafaiai ; 946 Bramblin ; 947 Brambleghast ; 948 Toedscool ; 949 Toedscruel ; 950 Klawf ; 951 Capsakid ; 952 Scovillain ; 953 Rellor ; 954 Rabsca ; 955 Flittle ; 956 Espathra ; 957 Tinkatink ; 958 Tinkatuff ; 959 Tinkaton ; 960 Wiglett ; 961 Wugtrio ; 962 Bombirdier ; 963 Finizen ; 964 Palafin ; 965 Varoom ; 966 Revavroom ; 967 Cyclizar ; 968 Orthworm ; 969 Glimmet ; 970 Glimmora ; 971 Greavard ; 972 Houndstone ; 973 Flamigo ; 974 Cetoddle ; 975 Cetitan ; 976 Veluza ; 977 Dondozo ; 978 Tatsugiri ; 979 Annihilape ; 980 Clodsire ; 981 Farigiraf ; 982 Dudunsparce ; 983 Kingambit ; 984 Great Tusk ; 985 Scream Tail ; 986 Brute Bonnet ; 987 Flutter Mane ; 988 Slither Wing ; 989 Sandy Shocks ; 990 Iron Treads ; 991 Iron Bundle ; 992 Iron Hands ; 993 Iron Jugulis ; 994 Iron Moth ; 995 Iron Thorns ; 996 Frigibax ; 997 Arctibax ; 998 Baxcalibur ; 999 Gimmighoul ; 1000 Gholdengo ; 1001 Wo-Chien ; 1002 Chien-Pao ; 1003 Ting-Lu ; 1004 Chi-Yu ; 1005 Roaring Moon ; 1006 Iron Valiant ; 1007 Koraidon ; 1008 Miraidon ; 1009 Walking Wake ; 1010 Iron Leaves ; 1011 Dipplin ; 1012 Poltchageist ; 1013 Sinistcha ; 1014 Okidogi ; 1015 Munkidori ; 1016 Fezandipiti ; 1017 Ogerpon ; 1018 Archaludon ; 1019 Hydrapple ; 1020 Gouging Fire ; 1021 Raging Bolt ; 1022 Iron Boulder ; 1023 Iron Crown ; 1024 Terapagos ; 1025 Pecharunt.

### 14 espèces 906–1025 sans les quatre GIF de combat

- 990 Iron Treads
- 991 Iron Bundle
- 992 Iron Hands
- 993 Iron Jugulis
- 994 Iron Moth
- 995 Iron Thorns
- 1006 Iron Valiant
- 1008 Miraidon
- 1010 Iron Leaves
- 1017 Ogerpon
- 1022 Iron Boulder
- 1023 Iron Crown
- 1024 Terapagos
- 1025 Pecharunt

## Formes alternatives : constat dans le dépôt

### Sprites équipe/PC PokéSprite Gen 8

Le dépôt contient des sprites PC normaux et shiny pour de nombreuses formes alternatives, dont :
- Méga-Évolutions : icônes PC de nombreuses Méga formes, notamment Méga-Florizarre, Méga-Dracaufeu X/Y, Méga-Tortank, Méga-Ectoplasma, Méga-Lucario, Méga-Rayquaza, Méga-Mewtwo X/Y, etc.
- Formes régionales : plusieurs formes d'Alola, de Galar et de Hisui ont des icônes PC, par exemple Raichu d'Alola, Ninetales d'Alola, Persian d'Alola, Ponyta/Rapidash de Galar, Corsola de Galar, Zoroark de Hisui, Arcanine de Hisui et Samurott de Hisui.
- Autres variantes : formes Gigamax, Primo-Résurgence, motifs, couleurs, sexe et formes spéciales sont présentes de façon partielle.

Ces icônes ne suffisent pas à rendre une forme disponible : les quatre GIF de combat, les deux overworlds et le cri correspondant doivent aussi être associés à la forme.

### GIF de combat Showdown

- 193 fichiers de formes alternatives repérés avec un nom de forme dans le dossier Showdown ont leur quadruplet face avant/arrière normal/shiny.
- Aucune animation de combat Méga ou Primo n'est présente sous un nom de forme Méga/Primo dans ce dossier.
- Certaines formes régionales sont représentées, mais la collection ne constitue pas une couverture exhaustive des formes régionales.

### Overworld GameDataPacks

Le dossier contient 2 726 PNG, dont de nombreuses variantes suffixées (`_01`, `_02`, etc.) et leurs versions shiny. Certaines formes/états ont donc des ressources dédiées, mais le nommage du pack doit encore être rapproché d'un registre espèce-forme fiable. Le seul décompte de PNG ne valide pas toutes les directions et animations de chaque forme.

### Méga-Évolution et Primo-Résurgence

Le registre `assets/pokemon/battle/mega/animated/README.md` décrit dix GIF reçus, mais les dix fichiers binaires ne sont pas présents dans Git à la date de l'audit. Il n'est donc pas possible de valider les Méga formes au combat avec ces fichiers. Les icônes PC de Méga sont présentes, mais elles ne remplacent pas les animations de combat. Aucun kit complet de Primo-Résurgence n'est validé.

## Conclusion et corrections nécessaires

1. Les 120 espèces 906–1025 ne sont pas encore disponibles au sens de la règle stricte : il leur manque toutes le sprite équipe/PC normal.
2. Parmi ces 120, 14 manquent aussi les quatre GIF de combat.
3. Les formes alternatives ne sont pas toutes validées. Plusieurs icônes PC et variantes de combat existent, mais l'association complète par forme reste à établir.
4. Les Méga formes ont des icônes PC ; les animations de combat dédiées ne sont pas présentes dans le dépôt. Les dix GIF annoncés dans le README doivent être récupérés avant validation.
5. La Primo-Résurgence reste à auditer et à compléter.
6. Ne pas annoncer une espèce ou une forme comme « disponible » tant que chacun des huit éléments requis n'est pas vérifié pour cette forme précise.

Cet audit vérifie la présence et l'absence de chemins de fichiers dans Git. Il ne constitue pas une validation visuelle individuelle, un test runtime, une vérification juridique de provenance, ni une décision de disponibilité dans le Pokédex régional/scénario.

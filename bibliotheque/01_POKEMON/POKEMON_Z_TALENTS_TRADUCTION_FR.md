# Pokémon Z — traduction française des talents des 17 créations originales

État : première traduction documentaire, établie à partir des fichiers PBS sources conservés dans `assets/pokemon-z/source-data/PBS/`.
Sources directes :
- `pokemon.txt` — champs `Abilities` et `HiddenAbility` des espèces.
- `abilities.txt` — noms espagnols et descriptions des talents.

Les identifiants internes sont conservés strictement à l'identique. Les noms français proposés sont des libellés de bibliothèque ; ils ne remplacent pas les identifiants techniques. Les effets ci-dessous traduisent les descriptions PBS : ils ne certifient pas encore que chaque effet est correctement implémenté par le moteur source. Les formulations ambiguës ou les effets personnalisés devront être confrontés aux scripts de combat avant toute intégration.

## 1. Talents par espèce

| ID Z | Pokémon | Talent 1 | Talent 2 | Talent caché |
|---:|---|---|---|---|
| 899 | Cefireon | Paratonnerre (`LIGHTNINGROD`) | — | Œil Composé (`COMPOUNDEYES`) |
| 900 | Maidible | Hyper Cutter (`HYPERCUTTER`) | Intimidation (`INTIMIDATE`) | Sans Force (`SHEERFORCE`) |
| 901 | Zippectre | Farceur (`PRANKSTER`) | Fouille (`FRISK`) | Corps Maudit (`CURSEDBODY`) |
| 902 | Soundow | Régé-Force / Triage (`TRIAGE`) | Régé-Force (`REGENERATOR`) | Normalisation (`NORMALIZE`) |
| 996 | Cherrilier | Pédant (`PEDANTE`) | — | Colérique (`BERSERK`) |
| 997 | Royaleon | Royauté (`REALEZA`) | — | Toison Épaisse (`FURCOAT`) |
| 998 | Gourmaus | Isograisse (`THICKFAT`) | — | Gloutonnerie (`GLUTTONY`) |
| 1007 | Halcombate | Peau Céleste (`AERILATE`) | Échauffement / Limber (`LIMBER`) | Brise Moule (`MOLDBREAKER`) |
| 1008 | Serdupla | Cruauté (`MERCILESS`) | Amour Filial (`PARENTALBOND`) | Mue (`SHEDSKIN`) |
| 1009 | Zanghoul | Immunité (`IMMUNITY`) | Brutalité (`BRUTALIDAD`) | Impulsion Toxique (`TOXICBOOST`) |
| 1010 | Freyjynx | Voix de Valkyrie (`VOZVALQUIRIA`) | — | Peau Sèche (`DRYSKIN`) |
| 1011 | Fobeto | Grand Cauchemar (`GRANPESADILLA`) | — | Épouvante (`ESPANTO`) |
| 1012 | Constellar | Lévitation (`LEVITATE`) | — | — |
| 1013 | Luvourne | Multiécaille (`MULTISCALE`) | — | Écaille Spéciale (`MARVELSCALE`) |
| 1014 | Marolier | Tête de Roc (`ROCKHEAD`) | Armurbaston (`BATTLEARMOR`) | Sans Force (`SHEERFORCE`) |
| 1015 | Sudrasil | Fermeté (`STURDY`) | Téméraire (`RECKLESS`) | Herbogénèse (`GRASSYSURGE`) |
| 1018 | Auretosk | Aura Dorée (`AURADORADA`) | — | — |

Note : Soundow possède `TRIAGE` comme premier talent et `REGENERATOR` comme second talent ; les deux sont distincts. La ligne ci-dessus conserve leurs identifiants techniques, malgré la proximité de certains libellés français.

## 2. Dictionnaire des 39 talents utilisés

| Identifiant interne | Nom PBS espagnol | Libellé français retenu | Description française traduite du PBS |
|---|---|---|---|
| `LIGHTNINGROD` | Pararrayos | Paratonnerre | Le Pokémon est immunisé aux attaques Électrik. Lorsqu'il est touché par l'une d'elles, son Attaque Spéciale augmente. |
| `COMPOUNDEYES` | Ojocompuesto | Œil Composé | Augmente la précision de 30 %. Augmente également les chances de trouver des objets sur les Pokémon. |
| `HYPERCUTTER` | Corte Fuerte | Hyper Cutter | Empêche la diminution de l'Attaque du Pokémon. |
| `INTIMIDATE` | Intimidación | Intimidation | Diminue l'Attaque de l'adversaire. |
| `SHEERFORCE` | Potencia Bruta | Sans Force | Les capacités ayant un effet secondaire infligent 30 % de dégâts supplémentaires, mais perdent cet effet secondaire. |
| `PRANKSTER` | Bromista | Farceur | Les capacités de statut gagnent en priorité. |
| `FRISK` | Cacheo | Fouille | Révèle l'objet tenu par l'adversaire et augmente les chances de trouver des objets. |
| `CURSEDBODY` | Cuerpo Maldito | Corps Maudit | Lorsqu'il reçoit une attaque adverse, le Pokémon a 30 % de chances de la neutraliser pendant 2 à 3 tours. |
| `TRIAGE` | Primer Auxilio | Médecin (Triage) | Les capacités de soin bénéficient de la priorité. |
| `REGENERATOR` | Regeneración | Régé-Force | Restaure des PV lorsque le Pokémon est retiré du combat et renvoyé dans sa Poké Ball. |
| `NORMALIZE` | Normalidad | Normalisation | Toutes les capacités deviennent de type Normal et leur puissance augmente de 50 %. |
| `PEDANTE` | Pedante | Pédant | Augmente de 50 % les dégâts infligés par les capacités de type Psy. |
| `BERSERK` | Cólera | Colérique | Lorsque le Pokémon perd au moins la moitié de ses PV, son Attaque Spéciale augmente. |
| `REALEZA` | Realeza | Royauté | Accorde un bonus de dégâts de 50 % aux attaques de tous les types, et pas uniquement à celles correspondant au type du Pokémon. |
| `FURCOAT` | Pelaje Recio | Toison Épaisse | Augmente la Défense contre les attaques physiques. |
| `THICKFAT` | Sebo | Isograisse | Réduit de moitié les dégâts reçus des attaques de type Feu et Glace. |
| `GLUTTONY` | Gula | Gloutonnerie | Le Pokémon consomme la baie qu'il tient plus tôt que d'habitude. |
| `AERILATE` | Piel Celeste | Peau Céleste | Transforme les capacités de type Normal en capacités de type Vol et augmente leur puissance. |
| `LIMBER` | Flexibilidad | Échauffement | Empêche le Pokémon d'être paralysé. |
| `MOLDBREAKER` | Rompemoldes | Brise Moule | Ignore les talents défensifs de l'adversaire. |
| `MERCILESS` | Ensañamiento | Cruauté | Les attaques portées contre un adversaire empoisonné infligent toujours des coups critiques. |
| `PARENTALBOND` | Amor Filial | Amour Filial | Le Pokémon attaque deux fois ; la seconde frappe est moins puissante. |
| `SHEDSKIN` | Mudar | Mue | À la fin de chaque tour, le Pokémon a 30 % de chances de guérir d'un problème de statut. |
| `IMMUNITY` | Inmunidad | Immunité | Empêche le Pokémon d'être empoisonné. |
| `BRUTALIDAD` | Brutalidad | Brutalité | Les attaques de contact peuvent infliger une hémorragie. Une cible qui saigne a deux fois plus de chances de subir un coup critique. |
| `TOXICBOOST` | Ímpetu Tóxico | Impulsion Toxique | Augmente l'Attaque de 50 % lorsque le Pokémon est empoisonné. |
| `VOZVALQUIRIA` | Voz de Valquiria | Voix de Valkyrie | Les capacités sonores deviennent de type Glace et ont 30 % de chances d'effrayer (faire reculer) la cible. |
| `DRYSKIN` | Piel Seca | Peau Sèche | Les attaques de type Eau restaurent les PV du Pokémon, mais les attaques de type Feu lui infligent davantage de dégâts. |
| `GRANPESADILLA` | Gran Pesadilla | Grand Cauchemar | À la fin de chaque tour, retire un quart des PV d'un adversaire endormi. |
| `ESPANTO` | Espanto | Épouvante | Effraie l'adversaire et diminue son Attaque Spéciale. |
| `LEVITATE` | Levitación | Lévitation | Rend le Pokémon immunisé aux attaques de type Sol. |
| `MULTISCALE` | Compensación | Multiécaille | Réduit les dégâts reçus lorsque les PV du Pokémon sont au maximum. |
| `MARVELSCALE` | Escama Especial | Écaille Spéciale | Augmente la Défense lorsque le Pokémon souffre d'un problème de statut. |
| `ROCKHEAD` | Cabeza Roca | Tête de Roc | Annule les dégâts de contrecoup infligés au lanceur par ses propres capacités. |
| `BATTLEARMOR` | Armadura Batalla | Armurbaston | Empêche le Pokémon de recevoir des coups critiques. |
| `STURDY` | Robustez | Fermeté | Le Pokémon ne peut pas être mis K.O. en un seul coup lorsqu'il a tous ses PV. |
| `RECKLESS` | Audaz | Téméraire | Augmente la puissance des capacités qui infligent aussi des dégâts à leur utilisateur. |
| `GRASSYSURGE` | Herbogénesis | Herbogénèse | À son entrée au combat, crée un Champ Herbu pendant cinq tours. |
| `AURADORADA` | Aura Dorada | Aura Dorée | Augmente de 30 % les dégâts des attaques de type Électrik. |

## 3. Points de traduction et de validation

- Les descriptions sont traduites depuis les textes espagnols de `abilities.txt`, et non inventées à partir du seul nom du talent.
- Les noms des talents officiels utilisent autant que possible leur appellation française connue ; les talents personnalisés reçoivent un libellé français de travail.
- `REALEZA` est rendu par « Royauté » à titre provisoire. Sa description source indique un bonus de 50 % aux attaques de tous types ; il faut contrôler le code pour déterminer si cela remplace le STAB, s'y ajoute ou applique une autre formule.
- `BRUTALIDAD` utilise un effet personnalisé d'hémorragie. La définition de cet état et son interaction avec les coups critiques doivent être contrôlées dans les scripts.
- `ESPANTO` et `VOZVALQUIRIA` mentionnent « espantar » / « hacer retroceder » : « effrayer » est ici une traduction du recul en combat, pas une altération de statut confirmée.
- `BERSERK` ne précise pas dans le texte PBS si le déclenchement est une seule fois ou répétable ; ne pas ajouter cette règle sans vérifier le code.
- Les effets de `TRIAGE`, `REGENERATOR`, `MERCILESS` et des autres talents existants sont repris selon la description de cette version de Pokémon Z, qui peut différer des jeux officiels.
- Les descriptions ne constituent pas une spécification technique d'implémentation. Le contrôle des scripts d'effets reste à faire avant intégration dans Sunset Arise.

## 4. Prochaine vérification technique

1. Rechercher les constantes et scripts d'effets associés aux 39 identifiants.
2. Vérifier les écarts entre la description PBS et le comportement réel du code.
3. Clarifier les effets personnalisés (hémorragie, recul, Royauté, Épouvante).
4. Produire ensuite une fiche finale par espèce dans le catalogue principal, puis poursuivre l'audit des ressources graphiques manquantes.

Aucune forme Gigamax n'est incluse dans ce catalogue ou dans la sélection des créations de Sunset Arise.

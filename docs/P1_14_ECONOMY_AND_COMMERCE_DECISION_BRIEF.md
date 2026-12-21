# P1.14 — Note de décision fonctionnelle sur l'économie et les commerces

**Responsable :** IA2 — P1  
**Statut :** analyse préparatoire ; aucune option ci-dessous n'est approuvée par le propriétaire.  
**Périmètre :** économie, commerces et inventaire hors combat ; les prix et catalogues concrets restent des données de contenu.

## 1. Sources et invariants déjà établis

Sources contrôlées :
- `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§6 et 10 ;
- B2 `GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` §§7–8 et 12 ;
- B3 `GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` §§1–11 ;
- B4 `GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` §§7–9.

Les règles déjà consignées sont :
1. les Poképièces sont l'unique monnaie du système économique de base ;
2. chaque ville possède un marché central avec des catégories d'objets de capture, de soin et d'exploration ;
3. le marché central inclut notamment des ressources nécessaires à la fabrication de Poké Balls et d'objets de soin, sans que cela confirme à lui seul un système de fabrication jouable ;
4. le marchand bazar est distinct du marché central et propose des objets tirés aléatoirement d'une liste dédiée ;
5. le Mew Caf est distinct du marché central ; les objets compétitifs y restent dans un circuit séparé ;
6. B4 confirme précisément la vente des six objets Pouvoir au Mew Caf ; aucun autre service/catalogue Mew Caf n'est confirmé dans le corpus contrôlé ;
7. les combats sauvages ne donnent pas de Poképièces ; les combats de dresseurs et les quêtes peuvent en donner ;
8. après une défaite totale, les soins sont payants si le joueur possède suffisamment de Poképièces et gratuits si son solde est insuffisant ;
9. B3 distingue les objets utilisables en combat des objets clés, de quête, de progression et des objets de soin hors combat ; B3 ne constitue pas un catalogue complet d'inventaire hors combat.

## 2. Décisions et entrées encore nécessaires

### P1-14-A — Source faisant autorité pour le Mew Caf

Fournir ou désigner le document source déjà approuvé décrivant le Mew Caf, sa portée et ses règles. Si aucun document plus détaillé n'existe, le propriétaire doit confirmer explicitement que la seule fonction retenue est la vente des six objets Pouvoir attestée par B4.

**État en attendant :** aucune autre fonction n'est présumée.

### P1-14-B — Catalogue, prix et services du Mew Caf

Pour chaque service ou article retenu, fournir :
- catalogue exact et éventuelles catégories ;
- prix en Poképièces ;
- conditions d'accès/déblocage ;
- limites d'achat, stock et renouvellement éventuels ;
- opération offerte et effets sur l'équipe, les objets ou la progression.

**État en attendant :** la vente des six objets Pouvoir est la seule fonction précisément attestée ; leurs détails commerciaux ne doivent pas être inventés.

### P1-14-C — Fabrication, récolte et ressources

**Décision du propriétaire reçue le 21 décembre 2026 :** intégrer un système proposant un nombre conséquent de ressources récoltables/obtenables et donner une utilité à presque toutes. La priorité n'est pas de recopier les recettes exactes de Pokémon Z : sa référence sert surtout à enrichir les familles de matériaux. Les effets dépendant d'une mise en scène 3D (par exemple les fumigènes) sont exclus du catalogue de base d'un jeu 2D.

La direction et le catalogue initial sont documentés dans `CRAFTING_AND_HARVESTABLE_RESOURCES_SPECIFICATION.md`. Ce document distingue les matériaux rapportés dans les références des ressources candidates proposées pour Sunset Arise, décrit les sources possibles et les débouchés envisagés, et réserve les emplacements, taux, quantités et recettes définitives au scénario, au Pokédex régional et à l'équilibrage.

**État :** direction générale approuvée ; catalogue final, recettes exactes, quantités, stations/lieux de fabrication et règles économiques détaillées restent à compléter. Les recettes de Pokémon Z non vérifiées ne doivent pas être présentées comme des faits. Les recettes documentées de Légendes Pokémon : Arceus constituent une référence comparative, pas une transposition automatique.

### P1-14-D — Marché central et commerce joueur

Confirmer ou fournir :
- le catalogue de chaque marché et les variations éventuelles par ville/progression ;
- les prix et leur éventuelle évolution ;
- achats à l'unité/en quantité, limites et disponibilité ;
- stocks illimités, limités, individuels ou partagés ;
- vente par le joueur, prix de revente, remboursement et règles d'annulation ;
- conditions d'accès ou restrictions par progression.

Aucune vente, limite, remise, revente ou règle de remboursement n'est actuellement approuvée par les sources contrôlées.

### P1-14-E — Marchand bazar

La séparation du bazar et son tirage aléatoire sont établis, mais pas :
- la liste des objets éligibles ;
- le nombre d'articles proposés par tirage ;
- la fréquence et le déclencheur de renouvellement ;
- les règles de répétition/absence d'un article ;
- les prix et les conditions d'accès.

Le propriétaire peut fournir une source existante ou arbitrer ces règles. Aucun catalogue aléatoire n'est reconstitué depuis les autres jeux.

### P1-14-F — Inventaire général hors combat

B3 couvre le sac en combat et précise quelles familles d'objets sont hors de son périmètre. Les règles générales suivantes restent à sourcer si elles sont requises : catégories de rangement, capacité/limites, empilement, objets consommables, objets clés/quête, transfert vers le PC ou stockage, acquisition et consommation hors combat.

**Question propriétaire :** existe-t-il une spécification d'inventaire globale ? Si oui, la désigner ; sinon, confirmer le périmètre de l'inventaire à documenter avant de fixer des limites ou comportements.

## 3. Matrice de traçabilité des règles établies

| Sujet | Source | Règle établie | Limite |
|---|---|---|---|
| Monnaie | Exploration §6.1 | Poképièces uniquement. | Montants et récompenses concrètes à sourcer. |
| Revenus | B2/B4 ; Exploration §6.1 | Dresseurs et quêtes peuvent donner des Poképièces ; combats sauvages non rémunérés. | Tables et montants par rencontre/quête. |
| Soins après défaite | B2 §8 | Payants si solde suffisant ; gratuits sinon. | Montants et lieu exacts dépendent du contenu. |
| Marché central | Exploration §6.2 | Présent dans chaque ville ; catégories d'objets listées. | Catalogue, prix, stocks et règles commerciales inconnus. |
| Bazar | Exploration §6.3 | Marchand distinct, objets aléatoires depuis une liste dédiée. | Liste, tirage, prix, renouvellement et accès inconnus. |
| Mew Caf | Exploration §6.4 ; B4 | Circuit distinct ; six objets Pouvoir vendus. | Source détaillée et autres services inconnus. |
| Sac de combat | B3 | Règles des objets utilisables en combat et familles hors périmètre précisées. | Ne définit pas l'inventaire global hors combat. |

## 4. Cas fonctionnels à vérifier après arbitrage

Ces cas sont des critères de revue futurs, pas des tests exécutés ni des comportements déjà approuvés.

1. **Monnaie unique :** aucun paiement ne consomme une devise autre que les Poképièces sans décision explicite du propriétaire.
2. **Solde insuffisant :** un achat ou service payant respecte la règle de refus ou la règle de service approuvée ; aucun solde négatif n'est supposé.
3. **Marché central :** l'article proposé, son prix, son stock et ses conditions correspondent au catalogue validé pour cette ville.
4. **Vente/remboursement :** aucune opération de vente ou de remboursement n'est disponible si elle n'est pas autorisée par la règle retenue.
5. **Bazar :** le tirage utilise uniquement la liste approuvée et suit la fréquence de renouvellement décidée.
6. **Mew Caf :** les objets/services proposés restent séparés du marché central et respectent la source approuvée.
7. **Fabrication :** si elle est retenue, les ingrédients sont consommés et le résultat produit selon la recette approuvée ; sinon, aucune action de fabrication n'est exposée.
8. **Inventaire :** limites, empilement et catégories respectent la spécification générale approuvée et ne contredisent pas B3.
9. **Défaite :** le coût des soins respecte B2 : paiement si le solde suffit, gratuité sinon.

## 5. Critères de clôture documentaire P1.14

P1.14 pourra être proposé à la clôture documentaire lorsque :
- les circuits marché central, bazar et Mew Caf sont distingués sans contradiction ;
- les catalogues/services nécessaires au premier périmètre sont sourcés ;
- les règles commerciales utilisées (prix, stock, achat, vente, renouvellement et restrictions) sont définies ou explicitement hors périmètre ;
- le statut de la fabrication est confirmé et, si elle existe, ses règles sont documentées ;
- le périmètre de l'inventaire hors combat et ses liens avec B3 sont définis ;
- les revenus et coûts restent cohérents avec B2/B4 ;
- les données concrètes sont traçables au scénario ou aux catalogues validés du propriétaire.

La validation technique de l'interface, du stockage d'inventaire, des transactions et de la persistance relève des phases techniques.

## 6. Actions suivantes

1. Le propriétaire répond aux décisions P1-14-A à P1-14-F ou fournit les documents qui les tranchent.
2. IA2 ne modifie les spécifications qu'à partir d'une décision explicite ou d'une source approuvée.
3. Les prix et catalogues concrets sont extraits des sources de contenu ; ils ne sont pas inventés à partir de la référence Noir 2 / Blanc 2.
4. IA2 réconcilie ensuite P1.14 avec B2/B3/B4 et l'audit P1.17.

## 7. Hors périmètre

Aucun prix, article précis, recette, service Mew Caf, stock, fréquence, limite, remise, remboursement ou contenu de catalogue n'a été inventé. Aucun code, POC, test pratique, intégration ou choix technique n'a été effectué.

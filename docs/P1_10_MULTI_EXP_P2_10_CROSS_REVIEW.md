# Revue croisée P1.10 / P2.10 — Multi Exp et autorité des récompenses

**Projet :** Pokémon Sunset Arise  
**Responsable de la revue fonctionnelle :** IA2 — P1  
**Date :** 21 décembre 2026  
**Statut :** revue documentaire effectuée ; aucun arbitrage propriétaire supplémentaire n'est approuvé ; aucun test pratique exécuté.

## 1. Périmètre et sources

Cette revue vérifie la cohérence du contrat fonctionnel B4 avec la frontière d'autorité de combat P2.10, sans modifier les documents P2.

Sources contrôlées :
- `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` §§2.2–2.2.2 (B4) ;
- `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §8 et sections de commit des résultats ;
- `docs/architecture/P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md` §§5–6 ;
- `docs/architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §4 ;
- `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` BA-GAME-05 à BA-GAME-07 ;
- `docs/P1_OWNER_DECISION_REGISTER.md` §3.

## 2. Invariants B4 confirmés et alignés avec P2.10

Les règles déjà établies dans B4 §2.2 sont correctement reflétées par le contrat P2.10 :
1. Multi Exp activé : chaque participant admissible reçoit 100 % de son EXP individuelle normale, même s'il a été remplacé avant le K.-O.
2. Les Pokémon jamais envoyés sur le terrain se partagent une enveloppe unique de 60 % de l'EXP attribuée au participant ayant porté le K.-O. ; il ne s'agit pas de 60 % par réserviste.
3. Un participant K.-O. ne reçoit pas l'EXP du K.-O. concerné.
4. Si les six Pokémon ont participé, aucune enveloppe de réserve n'est distribuée.
5. Les réservistes ne reçoivent pas d'EV ; les EV suivent séparément la participation.
6. Multi Exp désactivé : aucune enveloppe de réserve ; les participants suivent la distribution individuelle Gen V de B4.

Le contrat P2.10 §8 renvoie correctement à B4 pour l'autorité fonctionnelle. Il ne fixe pas de politique d'arrondi à la place de B4 et précise que le total de l'enveloppe ne doit pas dépasser 60 %. Le cross-review P2.10 et le pack de fixtures maintiennent également les cas conditionnels comme dépendants d'une décision propriétaire.

**Conclusion de cohérence :** aucun conflit documentaire matériel n'a été trouvé entre les invariants B4 et leur représentation dans le contrat P2.10. IA2 n'a modifié aucun fichier P2.

## 3. Arbitrages B4 toujours ouverts

| ID | Sujet | État |
|---|---|---|
| P1-10-A | Arrondi de l'enveloppe et des parts, reliquat non distribué | Proposition floor, à approuver ou remplacer. |
| P1-10-B | s = 1 pour le calcul individuel de chaque participant avec Multi Exp actif, sans Exp. Share Gen V parallèle | Interprétation proposée, à approuver ou remplacer. |
| P1-10-C | Attribution de l'enveloppe en cas de K.-O. résiduel, environnemental, auto-K.-O. ou simultané | Aucun auteur/bénéficiaire ne doit être inventé ; arbitrage attendu. |
| P1-10-D | Admissibilité des réservistes de niveau 100 dans le dénominateur n | Exclusion proposée, à confirmer ou remplacer. |
| P1-10-E | Portée temporelle de la participation pour chaque K.-O. | B4 §2.2.1 propose qu'un Pokémon envoyé après un K.-O. ne devienne pas rétroactivement participant pour ce K.-O. ; clarifier que cela ne retire pas une éventuelle part de réserve déjà due s'il était membre de l'équipe et admissible au moment du K.-O. |

### 3.1 Point P1-10-E — distinction nécessaire

La formulation actuelle de B4 §2.2.1 est une proposition, pas un invariant explicitement approuvé. Elle doit distinguer deux situations :
- **Participation :** l'entrée sur le terrain après la résolution d'un K.-O. ne confère pas rétroactivement le statut de participant pour ce K.-O.
- **Réserve :** un Pokémon qui était déjà membre de l'équipe et admissible au moment de ce K.-O. peut recevoir la part de réserve prévue par B4, même s'il entre sur le terrain plus tard ; cette part dépend de son statut au moment du K.-O., pas d'une participation rétroactive.

La règle temporelle proposée est cohérente avec une résolution des K.-O. séparée et ordonnée. Elle ne doit toutefois pas être considérée comme approuvée sans confirmation du propriétaire. Si un Pokémon est ajouté à l'équipe après le K.-O., il ne doit pas être ajouté rétroactivement au calcul de réserve de ce K.-O. dans la proposition actuelle ; ce cas doit être confirmé dans la décision.

## 4. Vérification des fixtures P2.10

Le pack V1 sépare correctement :
- les exemples B4 explicites (1 000 EXP avec cinq ou deux réservistes ; 4 339 EXP avec trois réservistes) ;
- les fixtures conditionnelles utilisant floor et le reliquat ;
- les cas de participation après remplacement, participant K.-O., six participants, réservistes sans EV et Multi Exp désactivé ;
- les cas dépendant encore du propriétaire (niveau 100, attribution du K.-O., arrondi/reliquat et s = 1).

BA-GAME-05 à BA-GAME-07 distinguent aussi le comportement documentaire attendu de la validation d'implémentation. La présente revue n'ajoute aucune preuve de test et ne modifie aucun statut P2.10.

## 5. Actions documentaires IA2

1. Ajouter P1-10-E au registre propriétaire comme clarification à approuver, sans changer le statut des règles B4.
2. Maintenir B4 §2.2.1 comme proposition tant que le propriétaire n'a pas répondu.
3. Conserver les fixtures P2.10 conditionnelles comme non normatives.
4. Après réponse, mettre à jour B4 et demander au responsable P2 de réconcilier son contrat/fixtures si nécessaire.

## 6. Conclusion

P1.10 et P2.10 sont cohérents sur les invariants Multi Exp actuellement établis. Les propositions de calcul restent ouvertes. La revue identifie une clarification temporelle (P1-10-E) insuffisamment isolée dans le registre actuel. P1.10 reste non clôturée ; P2.10 reste sous la responsabilité de son propriétaire et n'a pas été modifiée par IA2.

Aucun code, test moteur, benchmark, POC ou intégration n'a été réalisé.

# Compatibilité des transformations et changements de forme en combat

Date : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : règles générales de compatibilité documentées ; espèces disponibles et tests techniques à compléter  
Références : mécaniques des jeux principaux, avec règles de Méga-Évolution Gen VII et Primo-Résurgence Gen VI comme références propres à ces extensions.

## 1. Objectif et principe général

Ce document définit comment les transformations retenues et les changements de forme Pokémon doivent coexister sans se neutraliser par erreur.

Une transformation temporaire majeure (Méga-Évolution ou Primo-Résurgence) et un changement de forme ordinaire ne doivent pas être confondus. Chaque changement de forme conserve son déclencheur canonique : objet tenu, talent, attaque, seuil de PV, état du terrain ou condition propre à l'espèce.

Le moteur doit représenter la forme active comme un état explicite de l'instance Pokémon. Il ne doit pas appliquer des bonus génériques ou cumuler arbitrairement les statistiques de plusieurs formes.

## 2. Compatibilité entre Méga-Évolution et Primo-Résurgence

Les deux systèmes sont distincts et compatibles dans un même combat :

- Chaque Dresseur peut Méga-évoluer au maximum un Pokémon par combat.
- Kyogre tenant l'Orbe Bleu et Groudon tenant l'Orbe Rouge subissent automatiquement leur Primo-Résurgence à leur entrée en combat.
- La Primo-Résurgence ne consomme pas l'utilisation de Méga-Évolution du Dresseur.
- Un combat peut donc contenir un Pokémon Méga-Évolué et un ou plusieurs Pokémon en forme Primo, y compris du même côté si le format et les équipes le permettent.
- Kyogre et Groudon peuvent chacun subir leur Primo-Résurgence au cours du même combat.
- Aucun bouton commun ou compteur partagé ne doit fusionner ces mécaniques.

La règle s'applique à la référence de combat Gen VI pour la Primo-Résurgence et Gen VII pour la Méga-Évolution. La variante de comportement de Pokémon Legends: Z-A n'est pas substituée automatiquement à ces références.

## 3. Cas particulier : Méga-Rayquaza et les météos primordiales

Rayquaza peut Méga-évoluer en connaissant Draco-Ascension, sans Méga-Gemme. Sa forme Méga active le talent Souffle Delta.

Les trois talents météorologiques concernés sont :

- Mer Primaire — Primo-Kyogre ;
- Terre Finale — Primo-Groudon ;
- Souffle Delta — Méga-Rayquaza.

Ces météos spéciales peuvent se remplacer entre elles, contrairement aux météos ordinaires qui ne peuvent pas les remplacer. Le moteur météo doit donc traiter explicitement les trois effets comme un groupe de conditions spéciales concurrentes, et appliquer l'ordre de résolution canonique des activations de talents. Il ne doit pas supposer que la première météo spéciale activée est définitivement prioritaire.

Conséquences à conserver :
- Souffle Delta peut remplacer Mer Primaire ou Terre Finale lorsqu'il s'active.
- Mer Primaire ou Terre Finale peuvent à leur tour remplacer Souffle Delta lorsqu'ils s'activent ensuite.
- La météo active dépend des Pokémon et talents encore actifs sur le terrain et de l'ordre des activations ; elle ne doit pas être fixée uniquement par l'ordre de sélection de l'équipe.
- Les effets propres à chaque météo (annulation des attaques Feu ou Eau, protection des faiblesses des Pokémon Vol) doivent être recalculés lorsque la météo active change.

Cette interaction doit faire partie des tests croisés météo / entrée en combat / changement de Pokémon / activation de talent.

### 3.1 Ordre d'activation des talents météo et interactions après Méga-Évolution

Lorsqu'une entrée simultanée déclenche plusieurs talents qui modifient la météo, les talents s'activent selon l'ordre normal de résolution des capacités d'entrée : en général du plus rapide au plus lent ; sous Distorsion, du plus lent au plus rapide. La météo spéciale activée en dernier remplace la précédente si la règle de cette météo l'autorise. L'ordre ne dépend pas de l'ordre arbitraire des lignes d'équipe.

Une Méga-Évolution peut remplacer le talent actif et déclencher un nouvel effet de talent. Méga-Rayquaza installe ainsi Souffle Delta au moment où il Méga-évolue. Terre Finale, Mer Primaire et Souffle Delta peuvent se remplacer mutuellement ; une météo ordinaire ne peut pas remplacer une météo spéciale active.

Après une Méga-Évolution réussie, l'événement global post-Méga doit également être distribué une fois. Il est utilisé par certains comportements existants, notamment :
- Opportuniste : récupère les augmentations de statistiques adverses admissibles déjà enregistrées et en attente ;
- Herbe Miroir : peut consommer l'objet pour copier les augmentations admissibles en attente ;
- Herbe Blanche : peut annuler les baisses de statistiques admissibles en attente ;
- Sac Fuite : peut provoquer le changement du porteur si une baisse admissible est en attente et si le changement est autorisé.

Ces effets ne sont pas des bonus automatiques de la Méga-Évolution : ils ne se déclenchent que si leurs propres conditions sont remplies. La Téracristallisation étant exclue, son événement dédié ne doit pas être activé.

### 3.2 Interaction avec les capacités et objets tenus

La transformation doit être traitée comme un changement réel de forme et de capacité active, pas comme une simple animation ou un bonus de statistiques.

**Capacités**
- Lors d'une Méga-Évolution réussie, le talent de la forme Méga remplace immédiatement le talent précédent. Les effets de l'ancien talent cessent ; le nouveau talent ne déclenche que les événements correspondant à son acquisition ou à son activation réelle.
- Certains talents peuvent donc se déclencher au moment de la transformation. Intimidation en est un exemple documenté ; Souffle Delta installe sa météo spéciale lorsque Méga-Rayquaza l'acquiert.
- Le moteur ne doit pas rejouer tous les événements d'entrée sur le terrain comme si le Pokémon venait d'être envoyé au combat.
- Après la transformation, l'événement global `onAnyAfterMega` est distribué une seule fois. Il est distinct de l'activation du nouveau talent et ne doit être déclenché ni par Primo-Résurgence ni par un changement de forme ordinaire.
- La Primo-Résurgence remplace également le talent normal par le talent de la forme Primo. Son talent météorologique est traité selon son propre timing d'entrée en combat ; aucun événement post-Méga ne doit être émis.

**Objets tenus et protection des objets de transformation**
- La Méga-Gemme compatible reste tenue et ne peut pas être retirée, volée, échangée, transférée ou consommée par les effets ordinaires de manipulation d'objets.
- Les effets Maladresse, Embargo et Zone Magique ne doivent pas bloquer une Méga-Évolution valide ni une Primo-Résurgence valide avec l'Orbe correspondant.
- Les Orbes Bleu et Rouge ne peuvent pas être retirés ou transférés du Kyogre ou Groudon auquel ils correspondent par les manipulations ordinaires.
- Ces protections sont conditionnelles à la correspondance espèce/objet : elles ne rendent pas les objets universellement inamovibles lorsqu'ils sont détenus par une espèce non compatible.
- Ces objets ne sont pas consommés par la transformation.

**Réactions d'objets à l'événement post-Méga**
L'événement `onAnyAfterMega` peut notamment permettre :
- à Opportuniste de récupérer les augmentations de statistiques adverses admissibles qui sont encore en attente ;
- à Herbe Miroir de copier les augmentations admissibles et de se consommer si ses conditions sont réunies ;
- à Herbe Blanche d'annuler les baisses de statistiques admissibles et de se consommer ;
- à Sac Fuite de provoquer le changement de son porteur si une baisse admissible est en attente et si le changement est autorisé.

Ces réactions dépendent des conditions propres à chaque capacité ou objet. Elles ne sont ni automatiques ni des bonus intrinsèques de la Méga-Évolution. Le déclencheur post-Méga ne doit pas être réutilisé pour la Primo-Résurgence.

Les détails de disponibilité des objets, des hooks et des protections sont référencés dans `GEN9_HELD_ITEMS_FUNCTIONAL_SPECIFICATION.md` et `GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`. La présente matrice fixe leur interaction avec les transformations ; elle ne remplace pas les spécifications individuelles.

### 3.3 Conservation des statuts, états volatils et effets déjà actifs

Une Méga-Évolution ou une Primo-Résurgence n'est pas un rappel suivi d'une nouvelle entrée sur le terrain. Elle ne doit donc pas déclencher le nettoyage des états normalement associé à un changement de Pokémon.

**Statut principal**
- Brûlure, paralysie, sommeil, gel, poison et poison grave restent attachés au Pokémon pendant sa transformation.
- La transformation ne guérit pas automatiquement un statut et ne réinitialise pas son compteur.
- Le poison grave conserve son palier pendant une Méga-Évolution. Le compteur ne suit que les règles normales de changement de terrain et de résolution résiduelle.
- Le nouveau type et le nouveau talent sont immédiatement utilisés pour les nouvelles vérifications d'immunité et de protection. Ils ne guérissent pas rétroactivement un statut déjà présent.
- Une éventuelle exception de guérison ou de changement de statut doit être explicitement définie par l'espèce, le talent, l'objet ou l'effet concerné ; elle ne découle pas de la transformation elle-même.

**États volatils du Pokémon**
- Les états volatils déjà présents restent actifs lors d'une Méga-Évolution ou d'une Primo-Résurgence, car le Pokémon ne quitte pas son emplacement.
- Leur durée et leurs déclencheurs continuent normalement : la transformation ne remet pas à zéro les compteurs d'apeurement, de confusion, de Provoc, d'entrave, de verrouillage ou autres conditions individuelles.
- Les règles propres à un état ou à une espèce restent prioritaires si elles prévoient une exception.

**Conditions de côté et d'emplacement**
- Protection, Mur Lumière, Voile Aurore, Vent Arrière, Rune Protect, Brume, pièges d'entrée et autres conditions de côté persistent pendant la transformation.
- Les conditions attachées à un emplacement, telles que Vœu ou les effets de soin différé, restent attachées à cet emplacement et se résolvent selon leur calendrier normal.
- Une transformation ne retire pas les pièges posés sur un côté et ne les déclenche pas une seconde fois.

**Météo et terrains**
- Les quatre terrains (Champ Électrifié, Champ Herbu, Champ Brumeux et Champ Psychique) ne sont ni supprimés ni renouvelés par une transformation en tant que telle. Ils conservent leur durée et leurs effets.
- Une capacité acquise par transformation peut toutefois installer, remplacer ou supprimer un terrain ou une météo si son effet canonique le prévoit. Dans ce cas, le système global concerné applique ses règles normales de changement et notifie les capacités et objets qui y réagissent.
- La Méga-Évolution de Rayquaza peut installer Souffle Delta ; les talents Mer Primaire, Terre Finale et Souffle Delta conservent leurs règles spécifiques de remplacement mutuel. Une transformation ne doit pas réinitialiser artificiellement les durées des autres effets.
- Les météos ordinaires, les terrains et les conditions globales non concernés par le talent nouvellement actif restent inchangés.

**Pièges d'entrée et timing de Primo-Résurgence**
- Les pièges d'entrée sont résolus lors d'une véritable entrée sur le terrain, pas lors d'une Méga-Évolution d'un Pokémon déjà actif.
- Pour Kyogre et Groudon, la référence Gen VI documentée reste prioritaire : les pièges d'entrée sont résolus avant la Primo-Résurgence automatique, puis les talents météorologiques sont activés selon l'ordre de résolution prévu.
- Un rappel puis un retour sur le terrain déclenche les pièges et événements d'entrée selon les règles normales ; la forme Primo, elle, est conservée jusqu'à la fin du combat.

Ces règles s'appuient sur les spécifications des statuts, conditions de côté, terrains, météos et changements d'équipe. Elles distinguent les états attachés au Pokémon, à un emplacement, à un côté et au champ global ; aucune transformation ne doit les réinitialiser en bloc.

### 3.4 Interaction avec la sélection et la résolution des attaques

**Ordre Méga-Évolution → attaque**
- La Méga-Évolution est résolue après les changements de Pokémon et avant les attaques du tour, conformément au modèle Gen VII retenu pour cette extension.
- Le Pokémon peut ensuite exécuter l'attaque qu'il a sélectionnée pour ce même tour : l'activation ne consomme pas cette action.
- Les statistiques, le type et le talent de la forme Méga sont immédiatement pris en compte pour la résolution de cette attaque et des interactions qui suivent.
- La Vitesse de la forme Méga participe à l'ordre d'action du tour selon la référence Gen VII déjà retenue ; les priorités et autres règles d'ordre restent appliquées normalement.
- Les effets d'une capacité acquise par Méga-Évolution s'appliquent seulement aux étapes de résolution qui surviennent après son activation. Ils ne réécrivent pas rétroactivement une action déjà résolue.
- Une Primo-Résurgence intervient à l'entrée en combat, selon son ordre propre ; elle n'est pas une action de sélection et ne remplace pas l'attaque du Pokémon.

**Attaques en deux tours et états de préparation**
- La phase de charge et la phase d'attaque d'une capacité en deux tours restent deux phases distinctes du mouvement.
- Une Méga-Évolution ne doit ni effacer ni relancer un état de charge déjà engagé. Si le Pokémon peut légalement effectuer sa transformation et que la phase d'attaque est sélectionnée, la forme active et ses caractéristiques sont utilisées au moment de la résolution de cette phase.
- Les états semi-invulnérables associés à certaines attaques continuent d'être gérés par leurs propres règles de ciblage et d'impact. La transformation ne rend pas automatiquement une cible atteignable et ne supprime pas l'état semi-invulnérable.
- Les exceptions canoniques à la Méga-Évolution pendant un état particulier, notamment le transport aérien de Chute Libre, restent applicables.
- Les attaques de recharge, de verrouillage, de répétition ou les attaques qui empêchent une nouvelle sélection conservent leurs règles normales ; la transformation n'accorde pas une action supplémentaire.

**Attaques qui changent la forme ou l'état du lanceur**
- Une attaque dont l'effet modifie la forme (par exemple Chant Antique pour Meloetta) applique ce changement à son étape normale de résolution. Elle ne déclenche pas l'événement post-Méga et ne consomme pas le compteur de Méga-Évolution.
- Draco-Ascension est la condition d'accès de Rayquaza à la Méga-Évolution dans les règles canoniques ; connaître cette attaque ne provoque pas à lui seul la transformation. Le joueur doit activer la Méga-Évolution via le dispositif prévu, puis l'attaque sélectionnée suit son exécution normale.
- Les attaques qui modifient les types, retirent temporairement un type, changent une capacité ou modifient des statistiques n'annulent pas automatiquement une forme Méga ou Primo. Leurs effets s'appliquent selon leur portée et leur durée propres.
- Si une attaque ou un effet provoque un changement de Pokémon, les règles de sortie et d'entrée s'appliquent. Les formes Méga et Primo persistent selon leurs règles respectives ; les transformations temporaires telles que Morphing prennent fin selon leurs propres règles.

**Morphing, Imposteur et Relais**
- Un Pokémon actuellement transformé par Morphing ou Imposteur ne peut pas Méga-évoluer, même si sa copie possède l'espèce et la Méga-Gemme correspondantes.
- Morphing peut copier un Pokémon déjà Méga-Évolué ; la copie reste toutefois une transformation par Morphing, pas une Méga-Évolution propre du Pokémon copieur.
- Relais transmet les crans de statistiques et les états volatils explicitement transmissibles par cette attaque, mais ne transmet pas une forme Méga, une forme Primo, une transformation Morphing, ni les changements de type ou de capacité qui ne font pas partie des éléments transmissibles.
- Une Méga-Évolution ou Primo-Résurgence déjà acquise par le Pokémon qui utilise Relais n'est pas transférée au remplaçant. Le Pokémon transformé conserve sa propre forme persistante s'il revient plus tard, selon les règles de la transformation concernée.
- Les effets de copie, d'appel ou d'exécution indirecte d'une attaque gardent leur contexte propre : une attaque appelée n'est pas une nouvelle action libre et ne doit pas pouvoir déclencher une seconde Méga-Évolution.

### 3.5 Exceptions de disponibilité et cas propres aux espèces

**Conditions qui n'empêchent pas à elles seules une Méga-Évolution**
- Un statut principal (sommeil, paralysie, brûlure, gel, poison ou poison grave) ne bloque pas l'activation.
- Les états volatils tels que confusion, apeurement ou attraction ne bloquent pas à eux seuls l'activation.
- Le Pokémon peut donc Méga-évoluer même si le statut ou l'état l'empêche ensuite d'exécuter l'attaque choisie.
- La sélection d'une action reste néanmoins requise selon la règle classique : une transformation ne doit pas devenir une action autonome permettant de contourner une situation où le Pokémon ne dispose d'aucune attaque/action à exécuter.
- Exception de ciblage : un Pokémon maintenu dans la phase aérienne de Chute Libre ne peut pas Méga-évoluer.
- Ces conditions sont des règles de disponibilité distinctes de la capacité à exécuter l'attaque ; ne pas les confondre dans un seul contrôle « peut agir ».

**Rayquaza**
- Rayquaza est l'exception à l'objet Méga-Gemme : il ne possède pas de Méga-Gemme dédiée.
- Dans la référence Gen VI / VII, il doit connaître Draco-Ascension pour accéder à sa Méga-Évolution.
- Draco-Ascension appris normalement est requis ; une copie temporaire de l'attaque par Mimique ne suffit pas.
- Rayquaza peut conserver un autre objet tenu pendant sa Méga-Évolution. Les protections de Méga-Gemme ne s'appliquent donc pas à son objet tenu ordinaire.
- Si Rayquaza est inclus dans le Pokédex final, ces règles remplacent pour lui la condition générique « tenir la Méga-Gemme correspondante ».

**Fin de combat, K.-O. et réanimation**
- Une forme Méga prend fin lorsque le Pokémon Méga-Évolué est mis K.-O. ; le Pokémon réanimé revient sous sa forme normale.
- Une forme Primo ne prend pas fin au K.-O. : Kyogre ou Groudon réanimé pendant le même combat conserve sa forme Primo et son talent associé.
- Les deux systèmes persistent lors d'un simple rappel puis retour sur le terrain, mais leur comportement après K.-O. est différent.
- À la fin du combat, les deux formes temporaires prennent fin et l'état de l'équipe est restauré selon les règles de chaque espèce.

**Capacités acquises par Méga-Évolution**
- Les changements de talent s'appliquent immédiatement au moment de la transformation ; le nouveau talent est utilisé pour les événements ultérieurs du même tour.
- Un effet de début de tour du talent précédent ne doit pas être exécuté rétroactivement après sa disparition. Exemple : Sharpedo ne reçoit pas le gain de Vitesse de Turbo à la fin du tour où il Méga-évolue ; les attaques de morsure exécutées après sa transformation utilisent toutefois Prognathe.
- Si la nouvelle capacité est une capacité d'entrée ou de météo, elle est activée selon son événement propre sans rejouer l'intégralité de l'entrée sur le terrain.
- Les formes Méga ayant des capacités comme Intimidation, Calque, Marque Ombre, Peau Féérique ou autres effets à déclencheur conservent le comportement normal de ce talent à son acquisition et pendant les événements suivants. Les interactions exactes sont celles du système de capacités, et non des exceptions génériques de transformation.

**Formes Méga issues de Pokémon Legends: Z-A et Mega Dimension**
- Le catalogue officiel de formes inclut les formes introduites dans Z-A et Mega Dimension comme candidates de données, mais cela ne signifie pas que le système de combat de Z-A est adopté.
- Les Méga-Évolutions Z sont des variantes de formes officielles distinctes. Leur mécanique Z-A (jauge de Méga-Force, durée limitée, réactivations multiples, vitesse de déclenchement des attaques et consommation accélérée de jauge pour les formes Z) n'est pas intégrée par défaut à Sunset Arise.
- La règle de base retenue pour Sunset Arise reste celle documentée dans la spécification Méga, fondée sur le modèle classique Gen VII : une Méga-Évolution par Dresseur et par combat, forme maintenue jusqu'à la fin du combat ou au K.-O.
- Le choix des formes Z à intégrer au Pokédex final, ainsi que toute adaptation de leurs propriétés spécifiques, doit être décidé dans le cadre de la sélection du roster et non déduit du simple catalogue.
- Les Méga-Évolutions rebelles de Z-A sont un format de rencontre distinct ; elles ne deviennent pas automatiquement un type de rencontre de Sunset Arise.

## 4. Changements de forme ordinaires

Les changements de forme Pokémon déjà définis par une espèce, une capacité, un talent, un objet ou une condition restent des mécaniques ordinaires du combat. Ils ne consomment pas l'utilisation de Méga-Évolution du Dresseur, sauf si une règle officielle propre à une mécanique indique explicitement le contraire.

Exemples représentatifs à prendre en charge si les espèces et les formes correspondantes figurent dans le Pokédex de Sunset Arise :

- Déclic Tactique : Exagide passe entre Forme Parade et Forme Assaut selon l'action utilisée.
- Mode Transe : Darumacho change de forme lorsque les conditions de son talent sont remplies.
- Météo : Morphéo change de forme et de type selon la météo active.
- Banc : Froussardine change de forme lorsque les conditions de son talent sont réunies.
- Rassemblement : Zygarde peut passer en Forme Parfaite selon les conditions de son talent.
- Déclic Fringale : Morpeko alterne ses formes selon son talent.
- Changement de forme par capacité ou par objet : appliquer les déclencheurs exacts de l'espèce concernée.

Les formes alternatives hors combat (par exemple les formes de Motisma liées à ses appareils ou les formes de Sancoki et Tritosor) relèvent de la gestion des formes et des données d'équipe ; elles ne sont pas des transformations de combat déclenchées par un tour. Cette liste est illustrative et non un catalogue exhaustif. Les règles détaillées de chaque talent, attaque ou objet restent définies dans leurs spécifications respectives.

Un changement de forme ordinaire :
- ne déclenche pas l'animation de Méga-Évolution ;
- ne consomme pas la limite d'une Méga-Évolution par Dresseur ;
- met à jour les caractéristiques, types, talents ou apparences que la forme concernée modifie réellement ;
- conserve les attributs individuels qui ne sont pas modifiés par la règle canonique ;
- doit pouvoir revenir à la forme précédente lorsque sa condition de retour est remplie.

## 5. Priorité et cumul des états de forme

Le moteur ne doit pas supposer qu'une instance Pokémon peut empiler toutes les formes possibles.

Règles :
1. Une forme temporaire est appliquée uniquement si ses conditions canoniques sont remplies.
2. Les effets d'une forme active sont remplacés ou conservés uniquement selon la règle propre à l'espèce et à la transformation.
3. Si deux transformations majeures semblent viser la même instance, le moteur vérifie une compatibilité explicite pour cette espèce ; en l'absence de règle officielle, la combinaison est refusée plutôt que cumulée arbitrairement.
4. Une forme Méga ou Primo possède sa fiche de statistiques, ses types et son talent propres. Les changements de forme ordinaires ne doivent pas écraser cette fiche par accident.
5. Une transformation qui modifie l'état d'une instance doit être résolue une seule fois par déclenchement ; la restauration d'un état ne doit pas rejouer les événements ni appliquer deux fois les changements.
6. Les effets de changement de forme qui sont des capacités ou talents ordinaires restent soumis aux règles d'activation, de priorité et de suppression de talents correspondantes.

La compatibilité détaillée entre chaque espèce et ses formes doit être encodée dans les données, et non déduite du seul nom de l'espèce.

## 6. Systèmes non retenus automatiquement

Les systèmes suivants ne sont pas ajoutés au jeu par cette spécification :

- Téracristallisation : explicitement exclue de Sunset Arise.
- Ultra-Burst : non retenu dans le périmètre actuel ; il dépend d'Ultranécrozélite Z et du système des capacités Z.
- Capacités Z : non retenues dans le périmètre actuel.
- Dynamax et Gigamax : non retenus dans le périmètre actuel.

Leur mention sert uniquement à éviter de les confondre avec les changements de forme standards. Leur intégration exigerait une décision de conception distincte. Leur absence ne doit pas empêcher les changements de forme ordinaires des Pokémon compatibles.

## 6.1 Conditions d'éligibilité par espèce et forme Méga

Les contrôles d'activation doivent s'appuyer sur la fiche de forme précise, pas uniquement sur l'identifiant d'espèce.

- Règle générale classique : seuls les Pokémon qui ne peuvent plus évoluer davantage peuvent Méga-évoluer ; une exception explicitement répertoriée peut remplacer ce contrôle général.
- Floette : seule Floette Éternelle, forme spéciale qui ne peut pas évoluer en Florges, est éligible à Méga-Floette. Une Floette ordinaire ne l'est pas.
- Zygarde : Méga-Zygarde est associé à la Forme Parfaite. Le contrôle vérifie la forme active requise.
- Rayquaza : exception à la Méga-Gemme ; Draco-Ascension doit être apprise normalement. Mimique ne suffit pas.
- Dracaufeu, Mewtwo et Raichu : les variantes X et Y sont des transformations distinctes. La gemme tenue sélectionne explicitement la forme correspondante.
- Absol Z, Carchacrok Z et Lucario Z : chacune requiert sa gemme Z dédiée. Les formes Z restent des variantes Méga distinctes, mais elles utilisent dans Sunset Arise la règle classique d'une seule activation par Dresseur et par combat, sans jauge, durée limitée ni cadence d'attaque Z-A.
- Les formes alternatives de Tatsugiri et les deux couleurs de Magearna ne créent pas de nouvelles espèces ou de gemmes supplémentaires lorsque leur association d'objet est partagée ; leur forme de départ doit néanmoins être conservée dans les données.

Le catalogue des Méga-Gemmes fournit la table de correspondance objet → forme. Les conditions spéciales d'espèce ou de forme doivent être conservées dans les données de contenu et vérifiées avant d'afficher le bouton d'activation.

## 7. Tests croisés requis avant implémentation

Les tests devront couvrir au minimum :

- Méga-Évolution et Primo-Résurgence dans le même combat ;
- Kyogre et Groudon en forme Primo dans un même combat double ;
- Méga-Rayquaza face à Primo-Kyogre et Primo-Groudon, dans les deux ordres d'activation de talents ;
- remplacement de Mer Primaire par Terre Finale, Souffle Delta, et inversement ;
- retrait puis retour d'un Pokémon Primo ou Méga ;
- K.-O., rappel et réanimation selon les règles distinctes de chaque transformation ;
- changement de forme ordinaire avant et après une Méga-Évolution, uniquement pour les combinaisons officiellement possibles ;
- capacité Morphing / Imposteur et interdiction de Méga-Évolution d'un Pokémon transformé ;
- sauvegarde/restauration d'un état sans double application des effets.

Les tests doivent comparer les résultats aux références de génération correspondantes. Les cas qui ne sont pas couverts par une règle officielle documentée doivent rester explicitement signalés comme à trancher, et non recevoir un comportement inventé.

## 8. Sources

- Bulbapedia — Primo-Résurgence et coexistence des systèmes : https://bulbapedia.bulbagarden.net/wiki/Primal_Reversion
- Bulbapedia — Méga-Évolution, conditions et exceptions : https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution
- Bulbapedia — changements de forme : https://bulbapedia.bulbagarden.net/wiki/Forme_changing
- Pokémon Showdown — documentation des formes en combat : https://github.com/smogon/pokemon-showdown/blob/master/data/FORMES.md
- Serebii — capacités météo de Rubis Oméga / Saphir Alpha : https://www.serebii.net/omegarubyalphasapphire/abilities.shtml
- Smogon — Souffle Delta : https://www.smogon.com/dex/ss/abilities/delta-stream/
- Smogon — Mer Primaire : https://www.smogon.com/dex/ss/abilities/primordial-sea/

Ce document est une spécification de compatibilité. Il ne constitue ni une implémentation du moteur ni une validation par tests exécutés.

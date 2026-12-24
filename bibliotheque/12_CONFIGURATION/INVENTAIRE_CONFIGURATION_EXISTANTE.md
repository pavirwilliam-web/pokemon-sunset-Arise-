# Inventaire des configurations existantes

**Contrôle effectué :** 24 décembre 2026.  
**Résultat :** aucun paquet autonome de configuration propre à Pokémon Sunset Arise n'a été identifié dans les emplacements sources examinés. Aucun fichier n'a donc été copié dans cette catégorie.

## Sous-dossiers réservés

Les sous-dossiers `parametres_audio`, `parametres_combat`, `parametres_graphiques`, `parametres_jeu`, `parametres_monde` et `plateformes` ne contiennent actuellement que leurs README de réservation.

## Vérifications effectuées

- `assets/pokemon-z/` : aucun fichier de configuration autonome identifié par nom ou extension parmi les données sources examinées. Les bases PBS et les fichiers de données du jeu source restent classés dans `09_DONNEES_ET_MECANIQUES`, pas comme réglages de Sunset Arise.
- `assets/reunion-dx/` : aucun paquet autonome de configuration identifié ; le contenu source est principalement une bibliothèque graphique, des données et des manifests.
- `data/` et `scripts/` : aucun fichier de configuration de paramètres de jeu identifié dans les arbres examinés.
- `.github/workflows/` : les fichiers YAML présents sont des workflows d'automatisation du dépôt, pas des paramètres audio, combat, monde ou plateforme du jeu.
- `third_party/pokemon-showdown/` : trois fichiers `tsconfig.json` sont des configurations de compilation TypeScript du composant tiers. Ils doivent rester avec ce composant et ne sont pas des configurations de Sunset Arise.
- `docs/` : les spécifications et décisions de conception sont des documents de référence, pas des fichiers de configuration directement consommables par le moteur.

## Règles de classement

1. N'ajouter ici que des paramètres explicitement destinés au jeu : valeurs de réglage, profils de plateforme, options audio/vidéo, règles de combat configurables et paramètres du monde.
2. Conserver les workflows GitHub, configurations de compilation et fichiers propres aux dépendances dans leurs emplacements techniques d'origine.
3. Ne pas convertir automatiquement une spécification documentaire en fichier de configuration exécutable.
4. Lorsqu'un vrai fichier de paramètres sera créé pour le jeu, documenter son format, ses valeurs par défaut, ses plages autorisées et sa plateforme cible.

**Statut :** catégorie documentée, en attente de véritables fichiers de configuration du jeu. Ce constat ne signifie pas que les décisions de configuration fonctionnelle du projet sont inexistantes ; elles sont consignées dans les documents de conception et d'architecture.

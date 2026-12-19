# Backlog — garde-fou anti-jargon du socle (ouvert 2026-12-04, traité le même jour)

`ppg-acceptance` (socle local, non encore épinglé par `uv.lock`) bannit, dans le texte visible, les
identifiants de la chaîne : slugs de séries (`` `xx-slug` ``), identifiants `snake_case`, appels
`module.fonction`, chemins de dépôt (`docs/…`, `*.yml`, `*.md`). Sur le `_site` du 2 décembre :
**34 pages en échec** (1 ar, 33 fr). Bilan détaillé : `docs/notes/bascule-socle-generaliste.md`.

## Fait (2026-12-04)

- **« Réserves » du catalogue de séries** : réécrites pour le lecteur par
  `data/reserves-lecteur.yml` (37 séries, remplacements exacts, aucun fait retiré), appliqué au
  catalogue par `uv run python scripts/reserves_lecteur.py` (texte amont gardé dans
  `_amont_<champ>`). **À relancer après chaque rafraîchissement du catalogue depuis tunisia-data**
  (`--verifier` dit s'il est à jour ; un remplacement introuvable fait échouer le script).
- **Sources** : `fr/agriculture/index.qmd` (renvoi à la note de synthèse passé en commentaire),
  `prestations_sociales/figures/assistance.py` fr+ar (renvoi au script de contrôle retiré),
  `fr/annexe-comptes-nation.qmd` et `fr/sante/_histoire.qmd` (« instantané »).
- **Figdata de l'éducation** régénérés (`site/fr/education/figures/fig_educ_{aides_dinars_constants,scolaire_montants,superieur_montants}.py`) :
  leurs sidecars portaient les anciennes réserves ; données identiques, seule la ligne
  « méthode/hypothèses » change.
- Résultat : **0 page en jargon** (`ppg-acceptance`, sans `--jargon-non-bloquant`).

## Reste

- **Remonter à tunisia-data** : les `caveats`/`perimetre` du catalogue restent des notes de
  fabrication ; une cinquantaine d'autres séries en portent (renvois `docs/…`, colonnes en
  `` `code` ``) sans être publiées aujourd'hui (réserves remplacées par celles des modules de
  figures, ou séries non affichées). Le jour où une figure les affiche, la recette le dira :
  ajouter la règle à `data/reserves-lecteur.yml`. Idéalement : un champ lecteur distinct à la
  source.
- **Style** des réserves réécrites : majuscules d'insistance et détails d'atelier (« relu sur
  l'image ») gardés tels quels, faute de relecture éditoriale ; à reprendre avec l'humain.
- Les en-têtes des figdata téléchargeables (`# méthode/hypothèses : …`) reprennent les réserves :
  propres pour les séries traitées, bruts pour les autres (non contrôlé par la recette).

## Volume « Entreprises publiques » rétabli (2026-12-04) — à relire
19 chapitres (24 `.qmd`, ~280 000 mots, brouillon du précis, 148 TODO) rétablis dans `structure-fr.yml`.
Plan de relecture (contrôles par script, échantillon de sources, dossiers par chapitre) :
`socle-socio-fiscal/docs/notes/en-attente-2026-12-04.md`, § 4 bis.

## Jargon du texte engendré (socle, 2026-12-06)

`ppg-check-jargon` lit désormais le site assemblé : 399 tournures dans les pages rendues (227 dans
`series-longues` : « couche texte », « non lue », « NON TRANSCRIT », « lus à l'image »), invisibles dans les
`.qmd` (texte engendré par les blocs Python). Détail : socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md, « Étape 5 ».

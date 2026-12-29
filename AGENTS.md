# Consignes pour les agents — repères socio-fiscaux (Tunisie)

Renvois et particularités du pays seulement. Les règles communes (suivi des tâches, backlog, questions à l'auteur
versées à `roadmap/decisions.yml`, délégation, mémoire, données, autonomie) sont dans `~/.pi/agent/AGENTS.md` et les
conventions de core (`../core/docs/conventions/`).

- **Démarrer une session** : `uv run --project ../core ppg-session start .` (réglages : `[session]` de `socle.toml`).
- **Backlog du dépôt** : `docs/notes/backlog-*.md`, un par chantier ; reprise : `backlog-reprise-precis-*.md`.
- **Présentation, installation, usage** : `README.md`.
- **Données et corpus JORT** : `~/projets/tunisia-data` (entrepôt de séries, PR sur une branche). Fiches « données »
  (paysage, lots d'enquête) : dans `roadmap/docs/notes/donnees/tunisia/`, jamais dans ce dépôt public (décision Q134 a).
- **Agents** : génériques de core + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors `herites/`,
  `.claude/agents/`, `opencode.json`). Convention : `../core/docs/conventions/core-et-surcharges.md`.
- **Modèle** : `~/projets/openfisca-tunisia` (corrections par le modeliste, en worktree depuis `origin/master`).
- **Édition arabe** (consigne du rédacteur) : `../core/docs/conventions/traduction.md` (Q280 a). Modification courante =
  co-rédaction fr et ar dans le même commit ; `ppg-translate` réservé à une première traduction de volume ou à un
  rattrapage ; contrôle traduction de `ppg-verify-all` à chaque PR ; `ppg-translate parity --meaning` sur les
  chapitres touchés quand le changement porte des chiffres ou des dates.
- **Politique IA** : `../core/docs/conventions/politique-ia.md` (Q308 a) : trailer `Assisted-by: <modèle>` sur tout
  commit produit avec un agent, sous-agents compris.

## Invariants du dépôt

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée (loi au JORT, pas le modèle).

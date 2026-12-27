# Consignes pour les agents — repères socio-fiscaux (Tunisie)

Renvois et particularités du pays seulement. Les règles communes (suivi des tâches, backlog, questions à l'auteur
versées à `roadmap/decisions.yml`, délégation, mémoire, données, autonomie) sont dans `~/.pi/agent/AGENTS.md` et les
conventions du socle (`../core/docs/conventions/`).

- **Démarrer une session** : `uv run --project ../core ppg-session start .` (réglages : `[session]` de `socle.toml`).
- **Backlog du dépôt** : `docs/notes/backlog-*.md`, un par chantier ; reprise : `backlog-reprise-precis-*.md`.
- **Présentation, installation, usage** : `README.md`.
- **Données et corpus JORT** : `~/projets/tunisia-data` (entrepôt de séries, PR sur une branche). Fiches « données »
  (paysage, lots d'enquête) : dans `roadmap/docs/notes/donnees/tunisia/`, jamais dans ce dépôt public (décision Q134 a).
- **Agents** : génériques du socle + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors `herites/`,
  `.claude/agents/`, `opencode.json`). Convention : `../core/docs/conventions/socle-et-surcharges.md`.
- **Modèle** : `~/projets/openfisca-tunisia` (corrections par le modeliste, en worktree depuis `origin/master`).

## Invariants du dépôt

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée (loi au JORT, pas le modèle).

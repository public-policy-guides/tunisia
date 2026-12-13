# Consignes pour les agents — repères socio-fiscaux (Tunisie)

Renvois seulement : le contenu vit dans le README, les notes et le socle.

- **Démarrer une session** : `uv run --project ../../socle-socio-fiscal socle-session demarrer .`
  (git du dépôt et de ses voisins, relais récents, taille de session ; réglages : `[session]` de
  `socle.toml`).
- **Backlog** : `docs/notes/backlog-*.md` (un par chantier ; reprise : `backlog-reprise-precis-*.md`). Tout report y va, jamais seulement dans la conversation.
- **Présentation, installation, usage** : `README.md`.
- Données et corpus JORT : `../../tunisia-data`.
- **Agents** : génériques du socle + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`socle-agents --configurer .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors
  `herites/`, `.claude/agents/`, `opencode.json`). Convention :
  `../../socle-socio-fiscal/docs/conventions/socle-et-surcharges.md`.

## Invariants

- Toujours `uv run` pour Python.
- Aucune affirmation sans source vérifiée.
- Ne pas committer sans relecture humaine, sauf consigne explicite.

# Backlog — lisibilité (GUI-30, contrôle `ppg-check-layout`)

Convention : `../core/docs/conventions/lisibilite.md`. Cliquet : `lisibilite.lock.yml` (un compte ne peut que baisser ;
le réécrire par `uv run ppg-check-layout --lock` après correction).

## Fait (29/12)

- tunisia #152 : ppg-core 59e0364 (core#413, D2 52 → 26) ; D1 60 → 6 (55 paragraphes coupés à une frontière de
  phrase par script, texte inchangé, fr et ar).
- tunisia #153 : D2 26 → 0, C5 3 → 0, D1 6 → 0 (intertitres aux mêmes places et mêmes identifiants en fr et ar ;
  fiches des entreprises publiques : fr seul) ; golden recapturé (15 pages) ; cliquet amorcé.
- Constats : 531 (socle a57ad52) → 505 (socle 59e0364) → 414 ; médiane des pages 82 → 90/100.

## Reports

- [ ] C2 (16 rafales de petites sections, surtout dans l'édition arabe) : regrouper, en gardant les ancres citées.
- [ ] B1 de `site/fr/entreprises_publiques/_transports.qmd` (ouverture et vue d'ensemble à 0,41, seuil 0,40).
- [ ] Intertitres arabes du lot 2 à faire relire par un arabisant.
- [ ] Restent au cliquet : C1 141, B3 120, C3 68, B1 43, C6 12, A1 8 (options `parties_mono_volume: aplatir`),
  C4 6 : à traiter par l'architecte (mode réorganisation) puis le rédacteur, par volume.

# Report à la session AR : agrégats sans monnaie constante (règle du 19/12)

Règle (socle, convention §11 ; `socle.editorial.nature_grandeur`) : un agrégat (dépense,
crédits, recettes, rendement, masse salariale, dépense d'une caisse ou d'un fonds) ne se
présente jamais en monnaie constante ; il se lit en part (PIB, dépense de l'État hors dette,
recettes, total pertinent). Un montant individuel (tarif, prix, bourse, salaire, allocation,
moyenne par habitant ou par agent) garde sa vue en monnaie constante.

Les pages `site/ar` ont leurs propres modules de figures (`site/ar/<volume>/figures/`) : les
corrections faites en fr ne s'y propagent pas. À reporter (commits fr de référence) :

| Volume / page | Correction fr | Commit |
|---|---|---|
| marché du travail, `_politiques_emploi` | FNE en part de la dépense de l'État, sans dinars de 2025 | 4dc79929, 6dd0f7fd |
| annexe budget de l'État | recettes votées/réalisées en % du PIB | 83b235f7 |
| prestations, `_logement_social` | prévisions du FOPROLOS en part des recettes ; ligne « prêts accordés (MD de 2025) » retirée | 1ac12764, 2a12bf75 |
| éducation, `_aides` | crédits cantines et bourses en part de la dépense ; colonnes MD de 2023 retirées des tableaux de crédits | 1ac12764, fedc00fe |
| éducation, `_depense` | dépense par ministère et masse salariale en part de la dépense de l'État ; colonnes dinars de 2023 retirées du tableau des programmes | fedc00fe |
| rémunérations, `_regime_statutaire_autonome` | crédits des missions Intérieur/Défense/Justice en part des rémunérations votées | 013d9d53 |
| santé, `_couverture` | DTS totales sans dinars de 2025 (par habitant gardé) | 87c34fde, 24dc3fad |
| prestations, `_prestations_familiales` | dépense de la CNSS 1990-2004 : vue en dinars de 2025 retirée | 020e28ae |
| fiscalité, `_timbre_enregistrement` | rendement : vue en dinars de 2025 retirée | 4f423ff9 |

Tri détaillé : `socle-socio-fiscal/docs/notes/tri-agregats-constants-tunisie.md`.

# Cadrage : retraduction des chapitres arabes en retard sur le FR

Établi le 2026-12-06. Mesure : `uv run python scripts/etat_traduction_ar.py --csv docs/notes/etat-traduction-ar.csv`
(lecture seule, sans réseau ; détail par chapitre dans le CSV). À relancer avant chaque lot.

## Constat

Les 11 volumes arabes (`structure-ar.yml`, hors volumes `edition: fr`) comptent 100 chapitres :
**41 traduits, 59 pages-relais** (« pas encore traduit », lien vers le FR). Presque toutes les
traductions datent du précis (dernier commit arabe : 2026-10-04 pour 38 d’entre elles) ; le FR a
continué d'évoluer jusqu'au 2026-11-25 dans le précis, puis dans les repères (bascule, plan par les
comptes, sections « Dans les comptes »). 264 ancres `sec-` du FR manquent à l'arabe.

Le script mesure le retard réel : il reprend le FR du précis **au commit qui a touché l'arabe en
dernier** et compte les lignes de prose FR ajoutées ou modifiées depuis (colonne
`lignes_fr_changees_depuis_trad`) ; le rapport de taille AR/FR (`rapport_ar_fr`, ≈ 0,8–0,95 pour une
traduction à jour) attrape les traductions partielles dès l'origine (`fiscalite/_tva` : 22 lignes
changées seulement, mais rapport 0,11 : l'arabe n'a jamais couvert le chapitre).

Trois classes (règle : R si ≥ 50 % des lignes FR ont changé ou rapport < 0,4 ; M si ≥ 3 lignes) :

| Classe | Chapitres | Prose FR | Lignes FR changées | Traitement |
|---|---|---|---|---|
| **R** retraduire | 16 | ≈ 1 340 k car. | 3 712 | traduction complète du FR actuel |
| **M** mettre à jour | 12 | ≈ 530 k car. | 276 | traduire les seuls passages changés (diff FR) dans l'arabe existant |
| à jour | 13 | ≈ 80 k car. | 10 | rien (contrôle de parité seulement) |
| relais | 59 | ≈ 2 840 k car. | — | première traduction : hors de ce chantier (décision à part) |

- **R** : `remunerations_publiques` (`_regime_conventionnel`, `_regime_indiciaire`,
  `_regime_marche_controle`, `_regime_statutaire_autonome`, `index`) ; `fiscalite`
  (`_droits_consommation`, `_impot_revenu`, `_tva`) ; `cotisations_sociales/_accidents_travail` ;
  `caisses` (`_comptes_longue_periode`, `_etat_caisses`) ; `prestations_sociales` (`_autres_risques`,
  `_matrice`, `_non_contributives`, `_prestations_familiales`, `index`).
- **M** : `fiscalite` (`_impot_societes`, `index`) ; `cotisations_sociales` (`_assiette`, `_bilan`,
  `_maladie`, `_pensions`, `_regimes`) ; `caisses` (`_histoire`, `_statut_cadre`, `index`) ;
  `retraites` (`_secteur_prive` : 23 lignes, `_secteur_public` : 151 lignes).

Ordre de grandeur du coût par modèle (R + M) : ≈ 1,9 M caractères FR à lire, ≈ 1,4 M caractères
arabes à produire (R entier, M par passages) — plusieurs centaines de milliers de jetons en sortie.
Sans outil, à la main d'un agent rédacteur chapitre par chapitre, c'est plusieurs dizaines de sessions.

## Méthode proposée

1. **Outiller avant de traduire** (principe « scripter au maximum ») : l'outillage du précis est en
   réserve dans `socle-socio-fiscal/docs/heritage/precis-traduction/` (`translate_sync.py` :
   traduction par modèle, découpage des gros chapitres, restitution des localisateurs et URL, garde
   contre la troncature ; `check_translation_parity.py` : ancres, étiquettes de figures, clés de
   citation, numéros de textes juridiques ; `traduction_en_retard.py`, `lot_traduction.py` ;
   consignes du prompt dans `conventions/translation_guidelines.md`). Le brancher au socle comme
   commande générique de paire de langues (chemins du manifeste `structure-<langue>.yml`, au lieu de
   `precis/<langue>/`), avec le présent `etat_traduction_ar.py` comme mesure (agent
   `developpeur-socle`). Ajouter un **mode M** : traduire le diff FR et l'insérer dans l'arabe existant
   (le précis retraduisait le fichier entier en repartant de l'ancienne traduction).
2. **Terminologie imposée au traducteur** : `glossaire.yml` (deux langues), `site/ar/libelles-comptes.csv`
   (termes des comptes et postes, avec statut), formes provisoires A/B/C de
   `docs/notes/relecture-ar-comptes.md`. Le prompt doit les recevoir, et la parité vérifier qu'ils
   sont employés.
3. **Contrôles** à chaque chapitre : parité (`check_translation_parity` porté), 0 ancre FR manquante,
   rapport AR/FR ≥ 0,7, rendu du volume arabe, `ppg-acceptance`, golden recapturé, relecture humaine
   par échantillon (numéros de lois et articles, montants, taux).
4. **Pilotes** pour calibrer avant le lot : un chapitre M court (`cotisations_sociales/_bilan`,
   14 lignes changées) et un R court (`caisses/_comptes_longue_periode`, 36 lignes).
5. **Ordre des lots** (un volume à la fois) : volumes peu touchés par la question C (« impôts ») et
   déjà proches d'à jour d'abord — `caisses`, `cotisations_sociales`, `retraites` (M), puis
   `prestations_sociales` et `remunerations_publiques` (R) ; **`fiscalite` après la réponse du
   relecteur** (la question C décide du terme « impôt » qui y revient à chaque ligne).
6. Les sections « Dans les comptes » / « passage » vers lesquelles les pages A1 arabes renvoient au
   FR (`sec-cot-pensions-comptes`, `sec-fst-serie`, `sec-ri-reperes-budgetaires`…) sont dans les
   chapitres R/M ci-dessus : une fois traduites, retirer les renvois au FR des pages de comptes arabes.

## Décisions prises (2026-12-06)

- **Modèle : Gemini** (comme le précis, `gemini-2.5-flash`). Clé d'API à fournir dans
  l'environnement local (`GEMINI_API_KEY`) : aucune n'est définie sur la machine au 2026-12-06 (le
  précis l'avait en secret GitHub Actions).
- **Outillage du précis branché au socle**, avec un **mode différence** (mode M) : étape 1 confiée
  à l'agent `developpeur-socle`.
- **En suspens** : budget, sort des 59 pages-relais, relecture arabophone.

## Décisions demandées à l'humain (texte initial)

- Modèle et budget de la traduction (le précis utilisait le palier gratuit de Gemini, plafonné par
  mois) ; ou traduction par agents de la session (coût en jetons, ci-dessus).
- Brancher l'outillage du précis au socle (étape 1) ou traduire à la main (agent `redacteur`).
- Sort des 59 pages-relais (2,8 M caractères FR) : même chantier ensuite, ou relais assumés.
- Relecture arabophone : qui relit les chapitres retraduits, et à quel rythme.

## Étape 1 faite (2026-12-06, socle non commité)

Outillage branché au socle : `ppg-translate` (`etat`, `parite`, `chapitre`, `difference`),
réglé par `[traduction]` de `socle.toml` (terminologie `glossaire.yml` + termes des comptes de
`site/ar/libelles-comptes.csv`, archive du précis, consignes `docs/traduction-consignes-ar.md`).
Doc : `socle-socio-fiscal/docs/traduction.md`. `ppg-translate status` redonne les chiffres
ci-dessus (41 traduits : R 16, M 12, à jour 13). Essai à blanc du pilote M :
`ppg-translate diff cotisations_sociales/_bilan --dry-run` → base « archive »,
4 changements (3 remplacer, 1 insérer), tous alignés, 10 blocs, 4 140 caractères, 1 appel.
`scripts/etat_traduction_ar.py` était un doublon de `ppg-translate status` : retiré le 29/12 (montée de core 1e7a66d).
Reste : clé `GEMINI_API_KEY`, puis pilotes réels (M `_bilan`, R `caisses/_comptes_longue_periode`).

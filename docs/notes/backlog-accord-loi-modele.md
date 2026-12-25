# Backlog — accord loi ↔ modèle (SOC-10, jalon tn-j6)

Outil : `ppg-agreement` (core #79). Lit `dispositifs/*.yml` (paramètres à `chemin`, `valeurs` saisies
d'après la loi) et l'instantané `data/instantanes.yml` ; planchers dans `agreement.lock.yml`.

## Gestes (rejouables)

    free -g   # available ≥ 10 Go
    systemd-run --user --scope -q -p MemoryMax=14G -p MemorySwapMax=0 uv run --with-editable \
      ../../openfisca-tunisia ppg-snapshots --module openfisca_tunisia:CountryTaxBenefitSystem \
      --from-measures dispositifs --output data/instantanes.yml
    uv run ppg-agreement --csv /tmp/agr-tn.csv        # --write-lock après une amélioration jugée

## Première mesure (25/12, openfisca-tunisia cb5901cd, core f850cd7)

- `dispositifs/irpp.yml` n'avait aucune section `parametres` : ajout de `bareme_irpp`
  (`chemin: impot_revenu.bareme`), valeurs 1990, 2017, 2025 saisies d'après le JORT (2017 : JORT
  n° 105/2016 p. 3831 ; 2025 : JORT n° 149/2024 p. 6429, couche texte de jort_texte.db ; 1990 : note
  commune DGI n° 3/2017, qui reproduit le barème en vigueur jusqu'au 31/12/2016) et non d'après les
  tableaux du chapitre, générés depuis le modèle.
- Résultat : valeur 3/3, date 3/3, texte 3/3 (100 %) ; **aucun désaccord**. Planchers écrits.
- `uv.lock` : ppg-core monté à f850cd7 (seule dépendance changée) pour disposer de `ppg-agreement`.

## Deuxième mesure (25/12 : déductions pour charges de famille ; openfisca-tunisia #580, core #80)

- `dispositifs/irpp.yml` : étape `irpp-famille-2019` (loi 2017-66, art. 54, JORT n° 101 du 19-12-2017,
  p. 4289, couche texte ; effet aux revenus 2019 par l'art. 67 § 4) et cinq paramètres
  `deduction_famille_{chef_de_famille,enf1..enf4}` (`impot_revenu.deductions.famille.*`), valeurs
  1990 (code de 1989, art. 40, JORT n° 1 de 1990, p. 8, lu à l'image) et 2019.
- openfisca-tunisia #580 (0.200.2) : référence JORT de la valeur de 1990 des cinq paramètres (le modèle
  n'en avait pas, ou une entrée non datée sans acte) ; instantané capturé sur cette branche.
- core #80 : `act_ids` ne franchit plus une mention de journal (le faux acte « loi 101 » créait 5
  désaccords de texte à 2019). Report « Pour le core » ci-dessous : **fait**.
- Résultat : valeur 13/13, date 13/13, texte 13/13 (100 %) ; planchers réécrits.

## Reports

- [ ] **Périmètre étroit** : un seul paramètre (le barème). Étendre aux paramètres IRPP dont le chapitre
  donne des valeurs vérifiées : déductions pour charges de famille (`impot_revenu.deductions.famille` : chef de famille et quatre enfants FAITS le 25/12 ; restent parent à charge, enfant étudiant, infirme),
  abattements des salaires et pensions (`impot_revenu.tspr.*`), seuil d'exonération
  (`impot_revenu.exoneration.seuil`), minimum d'impôt (`impot_revenu.minimum_impot.taux`, où un écart
  est déjà connu : palier 45 % 1997-1998, baisse 2017 — cf. backlog-irpp.md). Chaque ajout demande des
  étapes datées dans le dispositif (sinon désaccords de date) : à instruire avec le juriste.
- [ ] **Étapes du dispositif non publiées** (constaté 25/12) : aucune page rendue ne reprend les
  `etapes` de `dispositifs/irpp.yml` (ni le texte de l'étape 2017 ni celui de 2019) ; la chronologie de
  la page IRPP n'est pas câblée sur le dispositif. À vérifier avec le socle (`policies` de
  structure-fr.yml) avant de compter sur le dispositif pour l'affichage.
- [ ] **Autres dispositifs** : seul `irpp.yml` existe ; IS, TVA, cotisations sociales à créer.
- [x] (25/12, core #80) **Pour le core (session roadmap / socle)** : `act_ids` lit un faux acte « loi 105 » dans « loi de
  finances pour l'année 2017, JORT n° 105 » (fenêtre de 60 caractères après « loi » qui franchit
  « JORT n° »). Sans effet ici (symétrique), mais peut créer des désaccords de texte ailleurs.
- [ ] **Arbre principal de tunisia** (constaté 25/12) : fichiers modifiés non commités, d'une autre
  session ou orphelins — education/figdata/fig_educ_{scolaire,superieur}_montants.*,
  fiscalite/figdata/fig_commerce_exterieur_regime.*, fig_tva_rendement.csv,
  prestations_sociales/figdata/fig_pnafn_allocation.*, non suivis : site/fr/education/tn,
  fiscalite/figdata/fig_depenses_fiscales.*. Non touchés ; à rattacher à leur session ou à décider.

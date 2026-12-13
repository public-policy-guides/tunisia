# En attente — PIB de l'INS : millésime épinglé et copies périmées (09/12/2026)

Signalement du chantier « veille / pivots » de `tunisia-data`. À verser au backlog
(`backlog-reprise-precis-transverse.md`, et `backlog-bascule-caisses.md` pour le point caisses)
par l'archiviste. Rien n'a été modifié dans les données ou les pages des repères ; seul
`pivots.lock.yml` a été ajouté à la racine.

## Constat

- L'INS a mis à jour ses comptes annuels (page `statistiques/73`, « mise à jour 03-08-2026 ») :
  PIB courant 2023 149 733,8 → 149 793,6 MD ; 2024 159 760,6 → 159 852,7 MD ; 2025 171 642,1 MD.
- **Les séries principales des repères suivent déjà ce millésime** : `pib-courant-par-base`,
  `pib-courant-enchaine`, `denominateurs-depenses-etat-pib` viennent de l'édition PDF 2021-2025
  des Comptes de la nation, qui porte les mêmes chiffres.
- Millésime épinglé dans `pivots.lock.yml` : `pib-courant-ins` = `2026-08-03`. Contrôle :
  `uv run --project ../../socle-socio-fiscal socle-pivots --etat` (convention :
  `socle-socio-fiscal/docs/conventions/pivots.md`).

## Copies de l'ancien PIB relevées par `socle-pivots --etat`

Exclues à bon droit (raison dans `pivots.lock.yml`) : `cnat-pib-nominal` et `cnat-secteurs-controles`
(toutes éditions côte à côte), `bct-pib-emplois-long` (relais BCT), `irpp-ratios` (PIB du ministère
des Finances, qui garde l'édition 2020-2024 : voir `tunisia_data/build/irpp.py`).

Restent signalées, **à trancher par le chantier caisses** :

- [ ] `site/{fr,ar}/caisses/figdata/fig_caisses_s1314_organismes.csv` (2023 et 2024) et
      `fig_cnss_comptes_post_2004.csv` (2023) : le dénominateur PIB est pris dans `irpp-ratios`,
      donc **PIB du ministère des Finances**, en retard d'une édition sur l'INS. Soit passer à
      `pib-courant-par-base` (INS, édition en vigueur), soit garder le PIB du ministère et le dire
      dans la figure, puis ajouter ces fichiers à `ignorer` avec la raison.

Contre-essai `socle-pivots --monter pib-courant-ins 2026-08-03` (plan seul, rien d'écrit) :
séries du cache conformes à l'amont (`cnrps-taux-equilibre` ne diffère que par l'écriture des
nombres, `223000.0` → `223000` : gardée) ; les 6 lignes ci-dessus restent périmées avec le
diagnostic « la figure lit `irpp-ratios`, écartée dans `ignorer` ». La montée du PIB de l'INS ne
les règle donc pas : c'est bien une décision du chantier caisses (ou un pivot « PIB du ministère
des Finances » à déclarer).

Suite du 09/12 : pivot **`pib-minfin`** déclaré dans `tunisia-data` (millésime `2026-09-01`,
classeur LF2026) et épinglé ici (`series: [irpp-ratios, masse-salariale-ratios,
pib-courant-par-base]`). Le socle ne compte plus comme périmée une valeur en vigueur d'un autre
pivot épinglé dans les fichiers qu'il atteint : `socle-pivots --etat` rend 0 (les 6 lignes
ci-dessus portent le PIB du ministère, en vigueur pour `pib-minfin`). **Le choix éditorial reste au
chantier caisses** : garder le PIB du ministère (et le dire dans la figure) ou passer au PIB de
l'INS ; il n'y a plus d'alerte, pas de décision prise.

## Autres suites

- [x] Cache rattrapé sur `tunisia-data` le 09/12 (`socle-pivots --monter pib-minfin 2026-09-01
      --ecrire`) : `irpp-ratios` (colonne `pib_cnat_MDT` : 2012-2014 en base 2015 rétropolée,
      2023-2024 dernière édition ; 4 colonnes de rupture ajoutées ; `pib_minfin_MDT` inchangé) et
      `pib-courant-par-base` (provenance seule : classeur LF2026). Volumes rendus (`socle-assembler
      --volumes`, fr : `.`, caisses, compensation, cotisations_sociales, fiscalite,
      prestations_sociales, remunerations_publiques, retraites ; ar : caisses, cotisations_sociales,
      fiscalite, prestations_sociales, retraites ; codes 0). Comparaison des 33 figdata touchés :
      9 changent, **texte de provenance seul** (« Indicateurs des finances publiques 2025 » →
      classeur LF2026), aucun chiffre ; aucune figure ne lit `pib_cnat_MDT`. `--etat` et plan
      `--monter` à 0.
- Pivot `ipc-base2015-bct` épinglé (`2026-07-07`, Rapport annuel 2025 de la BCT) : cache identique.

- [ ] Le registre des dénominateurs au PIB (`docs/notes/registre-denominateurs-pib.yml` du précis
      archivé, lu par `socle.denominateurs`) n'a pas été repris ici : le reprendre, avec le pivot et
      le millésime de chaque ratio.
- [x] `socle-pivots --etat` branché dans `socle-verifier-tout` (contrôle `pivots`, socle, 09/12) :
      « 6 pivot(s) : 6 à jour » ; sauté en CI (dépôt de données absent). `--etat` cherche aussi
      les valeurs remplacées écrites en dur dans le texte des pages : 0 ici.
- [ ] **Chiffres de pivot en vigueur écrits en dur dans le texte** (`socle-pivots --etat --textes`,
      09/12) : 85 occurrences — `site/fr/annexe-pib.qmd` (67 : tableaux PIB par base, BCT, ministère,
      INS) et `site/fr/annexe-comptes-nation.qmd` (18). Une révision les rendra faux sans que le rendu les corrige : citer le
      millésime près du tableau, ou les remplacer par une valeur lue dans le cache. À trancher par
      le chantier des annexes.
- Pivot `pib-courant-bct` épinglé (`2026-11-24`, relevé du portail statistique de la BCT, série
  `bct-pib-emplois-long`) : cache identique. L'exclusion `bct-pib-emplois-long` est retirée de
  `ignorer` sous `pib-courant-ins` : les valeurs du relais sont désormais légitimes au titre de leur
  propre pivot, contrôle plus fin qu'une exclusion globale ; `--etat` des 4 pivots à 0. Aucune page
  ne lit encore la série.
- Pivots `population-ins-cnat` (`2026-08-31`, Comptes de la nation 2021-2025) et `depenses-etat-minfin`
  (`2026-07-31`, classeur « répartition des dépenses » LF2026) épinglés (09/12) ; `--etat` des 6 pivots
  à 0. La population n'est portée par aucune série du cache (épinglée pour la recherche des valeurs
  révisées) ; aucun total révisé (11 972,2 ; 11 783,7) n'apparaît dans les pages. Les dépenses de
  l'État : 4 séries, ~40 figures ; le cache vient encore du classeur du 26-02-2026, identique.
- [x] Données basculées sur le classeur LF2026 (09/12, sorties identiques octet pour octet) ; plan
      `socle-pivots --monter depenses-etat-minfin 2026-07-31` : 3 séries `identique`, 3 `forme_seule`,
      rien à écrire ni à rendre.
- [ ] Valider `--monter --ecrire --rendre` sur un pivot dont les chiffres bougent, arbre propre
      (aujourd'hui le chantier de traduction arabe laisse des centaines de fichiers modifiés).

# Backlog — édition arabe (`site-ar/`)

État : édition arabe RTL créée dans `site-ar/`, en miroir de `site/`, pour les 3 volumes FR
(fiscalité, retraites, caisses). Build OK par
`uv run --no-sync socle-rendre --racine . --site site-ar --lang ar --strict` :
références OK (996 admissibles), 0 citation `[?]`, 0 mention interdite, 26 pages publiées,
glossaire + infobulles régénérés en arabe, `precis-ar.csl` sélectionnée. Les 60 tables
`site-ar/tables/*.md` sont byte-identiques à `precis/ar/{fiscalite,retraites}/tables/` (60/60).

Contenu recopié verbatim du précis (`precis/ar/<vol>/`) : chapitres `_*.qmd` + `index.qmd`
(renommés `index.qmd`, `_retraites_index.qmd`, `_caisses_index.qmd` comme en FR), tables, et
`_encadre_caisses.qmd` (inclus par `_retraites_index.qmd`).

## Chapitres arabes basculés, par volume

- **Fiscalité** : `index` + 12 chapitres. Traduits : `index`, `_impot_revenu`, `_impot_societes`,
  `_tva`, `_droits_consommation`. Pages-relais (stubs « non traduit ») : `_impot_fortune`,
  `_contributions_conjoncturelles`, `_patrimoine_immobilier`, `_timbre_enregistrement`,
  `_droits_douane`, `_taxes_fonds_speciaux`, `_regimes_incitation`, `_depenses_fiscales`,
  `_tva_tableaux`.
- **Retraites** : traduits `_retraites_index`, `_secteur_public`, `_secteur_prive` ; stub
  `_regard_banque_mondiale`.
- **Caisses** : tous traduits (`_caisses_index`, `_histoire`, `_statut_cadre`, `_comptes_regimes`,
  `_etat_caisses`, `_comptes_longue_periode`, `_chronologie`).

## Scrubbing des mentions interdites (comme en FR)

Les chapitres AR embarquent les mêmes fragments **français** (code `echo:false`, commentaires
HTML, notes éditoriales) que le précis FR. Le garde-fou socle refuse « openfisca ». Scrub mirroir
du FR (prose + commentaires HTML, jamais le contenu arabe) : `openfisca-tunisia` → `le paramétrage
interne` / `réf. interne` dans `_impot_revenu`, `_secteur_prive`, `_secteur_public`,
`_etat_caisses`. Les `import openfisca_tables` (code non publié) sont laissés tels quels, comme en FR.

## Reports / lacunes

1. **Socle non publié requis.** Le build AR exige le socle local (commit `7a78aad`,
   « rendu multilingue générique + CSL arabe »). Le `uv.lock` épingle le remote git à `6df043c`
   (sans la feature) : `uv run` seul retombe sur l'ancien socle (CSL `precis.csl`, pas de
   `--lang`). Contournement employé : `uv pip install -e ../../socle-socio-fiscal` puis
   `uv run --no-sync …`. **À faire par l'humain** : pousser le commit socle, puis `uv lock`.
2. **figtools `lang()` — détection de l'édition.** `figtools.lang()` déduit la langue du cwd via
   la convention précis `precis/<lang>/`. Pour la convention reperes (un dossier par langue,
   `site-ar/`), j'ai patché la **copie locale** `site-ar/figtools.py` (`-ar/` → `ar`). À remonter
   dans `socle` (figtools générique devrait recevoir la langue explicitement, p. ex. via
   `socle-rendre --lang` / variable d'env, plutôt que par heuristique de chemin).
3. **Dépendances figures arabes.** Les figures AR exigent `arabic-reshaper` et `python-bidi`
   (reshaping + bidi) et la police `site-ar/fonts/NotoNaskhArabic-Regular.ttf`. Deps ajoutées à
   l'extra `site` de `pyproject.toml` ; police copiée depuis `precis/scripts/fonts/`. Un shim
   `socle.figtools` devrait embarquer/déclarer ces éléments (candidat socle).
4. **Onglet « Base législative » incomplet en AR.** `figtools` lit `tables/<série>.liens.<lang>.yml`
   pour cet onglet ; ces YAML portent des chemins de paramètres du modèle (mention interdite) et
   n'ont donc **pas** été copiés (comme en FR). L'onglet arabe est donc sans contenu / dégradé
   (build non cassé). Même limite qu'en FR ; à traiter avec la base législative issue de
   `socle.dispositif`.
5. **Liens morts des pages-relais.** Les 10 stubs renvoient à `../../fr/<vol>/<chap>.html`
   (convention précis). Dans reperes, l'édition FR est à `site/` (livre combiné, autres noms de
   fichiers) : ces liens ne résolvent pas. Recopiés verbatim (fidélité) ; à recâbler si l'on veut
   un renvoi FR fonctionnel.
6. **figtools/openfisca_tables/tarifs/figures réutilisés depuis `site/`** (langue-agnostiques,
   scripts `.py` byte-identiques AR/FR dans le précis). Mêmes reports que le backlog fiscalité FR
   (shim socle à écrire pour `figure_tabs`, famille escalier, `write_figdata`, etc.).
7. **Glossaire.** `glossaire.yml` racine : champs `ar` ajoutés aux 90 entrées (insertion textuelle,
   FR préservé verbatim — 663 insertions, 0 suppression), tirés de `precis/glossaire.yml`. Le socle
   régénère `site-ar/_glossaire.qmd` + infobulles en arabe (`--lang ar`), repli FR si `ar` absent.

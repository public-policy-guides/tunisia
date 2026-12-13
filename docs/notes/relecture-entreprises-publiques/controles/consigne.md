# Consigne — relecture du volume « Entreprises publiques » (Tunisie), un lot de chapitres

## Contexte
Le volume `~/projets/public-policy-guides/tunisia/site/fr/entreprises_publiques/` (24 `.qmd`,
~280 000 mots) est un **brouillon** copié à l'identique (100 % des mots, contrôlé par script) du
précis `~/projets/precis-socio-fiscal-tunisie/precis/fr/entreprises_publiques/`. L'humain doit décider :
publier avec mention « brouillon », retravailler la forme, ou retirer le volume. Tu prépares sa
décision pour ton lot de chapitres. **Lecture seule partout** ; tu n'écris que dans
`/tmp/relecture-ep/dossiers/`.

Contrôles déjà faits par script (ne pas refaire) : `/tmp/relecture-ep/forme.json` (mots, titres,
blocs repliés, figures, « du PIB », « base 20xx », « constants », TODO, citations par chapitre) ;
`/tmp/relecture-ep/fidelite.txt`. Constats d'ensemble : aucun chapitre n'a de section « En bref » ;
quasiment aucun montant en dinars constants (règle 9) ; 5 pages HTML dépassent le budget de poids
(énergie, industrie, offices, secteur financier, transports).

Convention de forme : `~/projets/socle-socio-fiscal/docs/conventions/rediger-un-chapitre-court.md`
(lis-la, 60 lignes ; la version longue seulement en cas de doute).

## Travail par chapitre de ton lot
1. **Lire le chapitre une fois**, par plages (`read` avec offset/limit), sans relire.
2. **Vérification des sources par échantillon** : choisis N affirmations chiffrées ou datées
   (N = 1 par 2 500 mots, minimum 3, maximum 12), **en priorité montants et dates de réformes**
   (lois, décrets, plafonds, taux), réparties dans tout le chapitre. Pour chacune, confronte à la source :
   - textes juridiques : métadonnées `sqlite3 'file:/home/benjello/projets/PDFs-legislation-tunisie/jort_cache.db?immutable=1'`
     (table `textes` : numero, titre, date_signature, date_publication, jort_annee, jort_numero, pages ;
     `numero` souvent NULL → utiliser `coalesce`, chercher sans accents en LIKE et doubler par `textes_fts match`) ;
     fascicules PDF dans `~/projets/PDFs-legislation-tunisie/PDFs/JORT/<année>/fr/` (`pdftotext -f P -l P`) ;
   - rapports (ministère des Finances, Cour des comptes, rapports annuels) : catalogue de
     `~/projets/tunisia-data/sources/` (`entreprises-publiques*.md/csv`, `cdc-cloture-*`, `minfinances-*`)
     et `~/projets/tunisia-data/data/raw/{entreprises-publiques,minfin-rapports-ep,minfinances}/` ;
   - bibliographie : `references.json` du volume (clé → titre, JORT, pages, URL).
   Verdict par affirmation : `confirme`, `ecart` (dire lequel), `non_verifiable` (source introuvable
   localement — **ne pas télécharger**, pas de web). Contrôle aussi que la clé de citation existe dans
   `references.json` et que l'URL a la forme pist.tn attendue (sans l'ouvrir).
3. **Chiffres du texte contre les figdata** : 3 à 5 valeurs du texte confrontées aux CSV de
   `figdata/` (ou aux tableaux) qui les portent ; signale les écarts.
4. **Forme** (heuristiques, rapide) : plan type (règle 16), ruptures au premier plan ou noyées
   dans la chronologie, chiffres isolés sans série datée, PIB sans base, familles de chiffres mêlées
   (règle 10), récits de recherche dans le texte publié, passages hors sujet ou redondants avec
   un autre chapitre.

## Sortie
Pour chaque chapitre `_xxx.qmd`, écris `/tmp/relecture-ep/dossiers/xxx.md` (1 à 2 pages, en
français, ton sobre) :
```
# <titre du chapitre> (`_xxx.qmd`)
Mots : … · TODO : … · Figures : … · Taux d'erreur de l'échantillon : k écarts / n vérifiés (m non vérifiables)
## Ce que le chapitre établit        (5-8 puces)
## Ruptures                           (3-6, datées, avec le texte)
## Affirmations lourdes              (chiffres ou jugements qui engagent le volume : dette, garanties, pertes, réserves des commissaires aux comptes…)
## Vérification des sources          (tableau : affirmation (ligne) | source consultée | verdict | remarque)
## Chiffres contre figdata           (tableau court)
## Forme                              (constats + signal 1 = à corriger avant publication, 2 = à retravailler plus tard)
## Questions pour l'humain            (jugement, périmètre, neutralité, arbitrage entre sources)
## Reports et lacunes                 (ce que tu n'as pas pu faire, sources manquantes)
```
Et `/tmp/relecture-ep/dossiers/xxx.json` : `{"chapitre", "mots", "verifies", "confirmes", "ecarts",
"non_verifiables", "signal1": [..], "signal2": [..], "recommandation": "publier_brouillon|retravailler|retirer"}`.

## Économie
Modèle Sonnet, budget serré : filtre les sorties (`grep`, `head`), pas de lecture intégrale de
PDF (une page ciblée), pas de web, pas de sous-agents. Ton compte rendu final : 5 lignes au plus
par chapitre (taux d'erreur, recommandation, principal signal 1), plus **les reports et lacunes**.

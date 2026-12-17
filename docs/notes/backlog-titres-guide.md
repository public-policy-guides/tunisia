# Backlog — titres et désignation du site (« Guide des politiques publiques — Tunisie »)

Migration du 15/12/2026 (option B′, décision du 13-14/12 : titre « Guide des politiques publiques — Tunisie »,
« دليل السياسات العمومية — تونس », sous-titre commun, désignation « ce guide » / « الدليل »).

## Fait
- Titre et sous-titre des manifestes `structure-{fr,ar}.yml` et des accueils `site/{fr,ar}/index.qmd`.
- « précis » / « الملخّص » et « recueil » / « المؤلَّف » remplacés quand le site se désigne lui-même (≈ 350 lignes) ;
  gardés quand le mot désigne autre chose (recueil non officiel du code de la TVA, recueil des opérations de la
  Direction générale de la privatisation, recueils de 1909, FTUSA, CNSS, 2015, livre de Dafflon et Gilbert,
  « recueil de données », résumé d'une étude, « المؤلِّف » au sens d'auteur, repères historiques).
- Vues : « Le guide par les comptes / par thème », « الدليل حسب الحسابات / حسب المواضيع ».
- Titre d'ouvrage « *L'économie publique de la Tunisie. Population, production, revenus et action de l'État* »
  (À propos fr l. 11 et notices « Pour citer » fr/ar) remplacé par le titre du guide — à confirmer.
- Liens de `comment-constitue.qmd` vers le dépôt archivé du précis → `public-policy-guides/tunisia`.
- Titres arabes des § 1989 et 1995 de `retraites/_secteur_prive.qmd` (étaient en français).
- Outils et décisions ligne à ligne : `~/rendus-brouillons/titres-tn/` (`precis-decide.csv`, `recueil-final.csv`,
  `titre-ouvrage.csv`, `appliquer.py`).

## Reports
- CSL : les copies `precis.csl` / `precis-ar.csl` restent (nom invisible au lecteur). Passer à `csl: socle:guide`
  (ajoute les suffixes d'année aux citations ambiguës : golden à recapturer) et adapter `scripts/bascule_ar.py`,
  `site/ar/_metadonnees-pages.yml` et les pages générales fr qui déclarent `csl: precis.csl`.
- Autres désignations non relevées : « ce volume » / « l'ouvrage » quand ils visent le site entier ; passe arabe dédiée
  (équivalents de « deux versions du recueil » dans les glossaires, « المؤلف » sans chadda ambigu ailleurs).
- `fr/transport/_infrastructure.qmd:59` : « le recueil initial étant déjà construit », probable coquille pour
  « le réseau initial » (non corrigée : à vérifier).
- `structure-fr.yml` l. 1 et commentaires du portage (« du précis ») : histoire du portage, laissés.

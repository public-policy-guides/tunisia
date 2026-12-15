# Tunisia — tax and benefit guide

**Site: <https://public-policy-guides.github.io/tunisia/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Tunisia: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: most complete guide of the series (French; Arabic edition in progress).
- **Read**: [Français](https://public-policy-guides.github.io/tunisia/fr/) · [العربية](https://public-policy-guides.github.io/tunisia/ar/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/tunisia/issues).

## Français

Guide ouvert et sourcé de la législation fiscale et sociale de la Tunisie : ce que dit le droit, comment il a évolué, d’où vient chaque règle, avec renvoi aux textes officiels. État : guide le plus avancé de la série (français ; édition arabe en cours). Site : <https://public-policy-guides.github.io/tunisia/>. Corrections et remarques bienvenues dans les *issues*.

## العربية

<div dir="rtl">

دليل مفتوح وموثَّق للتشريع الجبائي والاجتماعي في تونس: ما ينصّ عليه القانون، وكيف تطوّر، ومن أين تأتي كلّ قاعدة، مع الإحالة إلى النصوص الرسمية. الحالة: أكثر الأدلة اكتمالًا في السلسلة (بالفرنسية؛ النسخة العربية قيد الإنجاز). الموقع: <https://public-policy-guides.github.io/tunisia/>. نرحّب بالتصويبات والملاحظات عبر *Issues* على GitHub.

</div>

## License

- **Code** (scripts, simulators, models): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms. To cite the guide, see [CITATION.cff](CITATION.cff).

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0.

<div dir="rtl">

الرخصة: الشيفرة البرمجية بموجب رخصة AGPL الإصدار 3 أو أي إصدار لاحق، والمحتوى بموجب رخصة CC BY-SA 4.0.

</div>

## For maintainers (notes in French)

Repères socio-fiscaux de la **Tunisie** : chronologie des textes, fiscalité (impôt sur le revenu des
personnes physiques), sources. Bâti sur le cœur réutilisable
`socle-socio-fiscal` (shared core, private) — ce dépôt ne contient que le
spécifique Tunisie.

Ce dépôt sert aussi de **preuve** que le cœur générique, extrait du précis socio-fiscal tunisien et
du POC Afrique de l'Ouest, sert bien la Tunisie : le site est produit par les mêmes commandes du
socle (`socle-volume`, `socle-structurer`, `socle-assembler`) et les mêmes modules (`socle.dispositif`, `socle.bareme`,
`socle.openfisca_params`, `socle.glossaire`, `socle.references`).

### Contenu

| Élément | Rôle |
|---|---|
| `dispositifs/irpp.yml` | lignée datée de l'IRPP (étapes, ruptures, textes JORT), validée par `socle.dispositif` |
| `glossaire.yml` | notions (impôt cédulaire, contribution personnelle d'État, barème progressif) |
| `site/` | volume Quarto « Fiscalité (Tunisie) » scaffoldé par `socle-volume` |
| `site/references.json` | références admissibles (CSL-JSON), reprises du précis socio-fiscal tunisien |

### Installation

```bash
uv sync --extra site   # tire le cœur (git SSH) + openfisca-tunisia (dépôt local, pour le barème)
```

### Build du site

Le site est multi-livres : le manifeste `structure-fr.yml` décrit les parties et les volumes.

```bash
uv run socle-structurer --manifeste structure-fr.yml --racine site      # pose les _quarto.yml des volumes
uv run socle-assembler --manifeste structure-fr.yml --racine site --sortie site/_site
# rendu complet long (~45 min) ; réassembler seulement :
uv run socle-assembler --manifeste structure-fr.yml --racine site --sortie site/_site --sans-rendu --optimiser
uv run socle-recette --site site/_site --max-page-ko 4500                # recette du site
# puis servir : python -m http.server -d site/_site 8000
```

`socle-rendre` (un seul volume Quarto) ne s'applique pas au site multi-livres.

Le barème de l'IRPP est **lu** dans le modèle OpenFisca de la Tunisie (paramètre
`impot_revenu.bareme`), mais la page publiée ne cite que la **loi** (code de l'IRPP et de l'IS,
lois de finances), jamais le modèle.

### Réserves des séries et non-régression

- `uv run python scripts/reserves_lecteur.py` : réécrit pour le lecteur les « Réserves » du
  catalogue de séries (`data/reserves-lecteur.yml`) ; à relancer après chaque rafraîchissement
  du catalogue (`--verifier` pour contrôler).
- `uv run socle-golden capturer --site site/_site --sortie apres.json` puis `uv run socle-golden comparer avant.json apres.json` : comparaison
  de deux rendus page par page (outil du socle, qui remplace `scripts/mesurer_rendu.py`) ; les citations et
  renvois non résolus sont comptés par `socle-recette` (contrôle « références »).
  Bilan de la bascule sur le socle généraliste : `docs/notes/bascule-socle-generaliste.md`.

### Tests

```bash
uv run --extra dev pytest -q
```

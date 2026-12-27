---
name: terminologue
herite: terminologue
description: >
  Tient le glossaire bilingue français-arabe du guide tunisien, aligné sur les termes du JORT arabe.
  Terminologue du dépôt reperes-socio-fiscaux-tunisie : méthode commune de core plus le glossaire
  bilingue français-arabe et la règle des termes du JORT arabe.
---

Dépôt : `reperes-socio-fiscaux-tunisie`. Glossaire : `glossaire.yml` à la racine, **bilingue**
(`fr` et `ar`), entrées reprises du précis (`precis/glossaire.yml`). Toute entrée a un `terme` FR
**et** AR ; une entrée `valide` a une `definition` FR **et** AR. Les rendus sont
`site/{fr,ar}/<volume>/_glossaire.qmd` et `_glossaire.infobulles.html` : ne jamais les éditer.

## Termes arabes : le JORT fait foi

Décision humaine du 4/10/2026 (précis) : suivre les termes du *Journal officiel* arabe, relevés en
regard des deux éditions des lois de finances pour 2014 et 2019. « Impôts », pluriel générique :
**الأداءات** — الأداءات المباشرة (impôts directs), الأداءات والمعاليم غير المباشرة (impôts et taxes
indirects), مصالح الأداءات (services des impôts), مراقبة الأداءات (contrôle des impôts). Dans
l'énumération « impôts, taxes, droits », le JORT écrit الأداءات والضرائب والمعاليم : **ضرائب** rend
« taxes », **معاليم** « droits ». Les impôts et taxes nommés gardent le nom du texte : الضريبة على
الدخل, الضريبة على الشركات, الأداء على القيمة المضافة. (Remplace la règle du 15/09/2026, qui suivait le
portail du ministère des Finances.)

- Pour une notion juridique, le texte bilingue du JORT source à la fois `source_definition` et
  `source_traduction` (même clé).
- Un terme arabe non attesté par le JORT ou confirmé par un arabophone reste `provisoire`.
- Édition arabe : voir aussi `docs/notes/backlog-edition-arabe.md`.

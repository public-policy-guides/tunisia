# Éducation nationale : D. 2012-2973 contre un barème absolu — notes du juriste (lecture seule)
Budget 40 min, épuisé. Aucun fichier modifié hors /tmp/lot2007/educ/.

## 1. D. 2012-2973 (lu)
- **D. n° 2012-2973 du 29/11/2012**, JORT n° 97 du 7/12/2012, **p. 3136** (le « Page NNNN » termine sa page : convention vérifiée, pdf 24 = p. 3136 ; art. 2-3 en p. 3137). PDF `JORT/2012/fr/Jo0972012.pdf`.
- **Nature : MAJORATION, pas un barème absolu.** Art. 1 : indemnité de sujétions pédagogiques (ISP), personnels de l'enseignement secondaire du ministère de l'éducation, « au titre de 2012 » : **+35 D/mois au 1/5/2012, +35 D au 1/1/2013**, mêmes montants pour tous les grades : professeur agrégé principal, agrégé, professeur principal hors classe, professeur principal, hors classe, professeur d'enseignement secondaire, technique, artistique, **maître auxiliaire A**, professeur 1er cycle (secondaire, technique, artistique), chef de travaux 1er cycle, **maître auxiliaire B, C, D**. Art. 2 : exclusive de toute autre majoration similaire.
- Textes jumeaux, même page ou p. 3137 : 2012-2972 (conseillers éducatifs, +35/+35), 2012-2974 (écoles primaires), 2012-2975 (surveillants) ; 2012-2971 (inspection, p. 3135).
- Le D. 2012-2973 ne figure pas parmi les barèmes de l'éducation nationale : ni lui ni D. gouv. 2017-347 (inspection seule) ne couvre les enseignants. **Barème absolu le plus proche : D. 2013-667 du 29/1/2013, art. 3**, JORT n° 11 du 5/2/2013, **p. 510** (pdf 14 de `Jo0112013.pdf`) : ISP mensuelle professeur principal émérite 807 ; principal hors classe 717 ; principal secondaire 642 ; secondaire émérite 693 ; **hors classe 623 ; secondaire 573 ; artistique 573 ; technique 573**. Ses visas (p. 509-510) citent D. 84-25, **D. 2007-267** et **D. 2012-2973** : c'est un barème net du transfert, postérieur à la 2e tranche (1/1/2013). (Entrée en vigueur : pas de date propre lue ; publication 5/2/2013 ; à confirmer.) Art. 9 : les grades du 1er cycle restent à l'ancien régime jusqu'à extinction.

## 2. Tranches de l'éducation nationale (lues)
- 2005-2007 : D. 2005-3214 (JORT 100 du 16/12/2005, p. 3584-3585) global 101,5 (principaux, agrégés) / 92 (autres professeurs, MA A) ; T1 33 / 30. T3 2007 : **D. 2007-1034, JORT 36 du 4/5/2007, p. 1475, au 1/5/2007 : 34,5 (agrégés, principal hors classe, [principal]) ; 31 (professeur, hors classe, technique, artistique, MA A) ; 25,5 (1er cycle, chef de travaux, MA B) ; 21 (C) ; 14,5 (D).**
- 2008-2010 : D. 2008-4100 (JORT 3 du 9/1/2009, p. 131-132) global 153 (groupe principaux) / 139 (professeurs, MA A) ; T1 mai 2008 : 51 / 46 ; mêmes totaux que J&S (D. 2008-4105). T2/T3 : D. 2009-1508 (JORT 41, p. 1398-1399), D. 2010-527 (JORT 25, p. 841-843) : **non relus ici** (reprise des 46/47 du modèle des maîtres auxiliaires A, qui les contient).
- **2011 : D. 2011-3319 du 27/10/2011, JORT 85 du 8/11/2011, arabe seul, p. 2611-2612 (tableau p. 2612, lu à l'image)** : à compter du 1/5/2011 : **62** (« مبرز أول », « مبرز », professeur principal hors classe, principal) ; **56** (hors classe, secondaire, technique, technique…, **maître auxiliaire A**) ; **45** (1er cycle, chef de travaux, **MA B**) ; **38** (**MA C**) ; **27** (**MA D**). Art. 2 : non-cumul. Les +91/+79/+73 sont ceux de l'inspection (D. 2011-3317).
- D. 2011-3318 (primaire), 3320 (conseillers éducatifs), 3321 (surveillants) : titres vus au catalogue, **montants non lus**.

## 3. Identité (grades couverts présents dans le modèle ou ancrés)
Le modèle n'a **aucun historique pré-2013** pour les enseignants de l'éducation (lycées, primaire, surveillants : première valeur = barème statutaire 2013). Seuls les maîtres auxiliaires A-D et les conseillers éducatifs ont une chaîne. Je ne peux donc ancrer les professeurs que par les niveaux J&S (756 / 806 / 886 au 1/5/2010), sous l'hypothèse « mêmes tranches » (vérifiée pour T3 2007 et le global 2008-2010 de l'éducation, voir §2).
Chaîne = niveau 2010 − M + 2011 + 35 + 35 (voir identites.csv) :
- professeur (A2) 756−340+56+70 = **542** ; barème 2013-667 **573** → **+31**.
- hors classe (A2) 806−340+56+70 = 592 ; 623 → **+31**.
- principal (A1) 886−408+62+70 = 610 ; 642 → **+32**.
Autres lectures : sans M (+56/70) → 882 (écart −309) ; M sans cran 2011 → 486 (−87). **Aucune ne tombe juste.** Même résidu que pour l'EPS (barème J&S 2014 = 573/623/642/717 : **les barèmes J&S 2014 recopient ceux de l'éducation 2013**). Le résidu (31 ; 32) n'est pas la T3 2007 (31 ; 34,5) : égalité seulement pour A2.
**Verdict par grade : refuté** (chaîne exacte non obtenue) pour professeur, hors classe, principal, technique, artistique ; **non testé** : principal hors classe (niveau 2010 inconnu), maîtres auxiliaires A-D (pas de barème absolu ; catégorie M indirecte), 1er cycle. **Contraste avec l'inspection** (lot 25) qui tombe juste : la différence est dans les entrées, pas dans la règle du transfert (M = 408 A1) ; la source de l'écart est donc très probablement **le niveau de départ du modèle pour les professeurs (1998-2007), non recoupé** — hypothèse, non prouvée.
Anomalie détectée : le modèle donne **636** (professeur d'enseignement secondaire technique, échelons 1-25, au 1/1/2013), 530,5 (1er cycle), 459, 356,125 : valeurs calquées sur les maîtres auxiliaires A/B/C/D, citées « D. 2012-2973 » alors que ce décret ne donne qu'une majoration. **D. 2013-667 art. 3 donne 573** au professeur de l'enseignement technique (p. 510) : désaccord modèle/loi de **+63 D** au moins à partir du 5/2/2013 ; pour 1/1-4/2/2013 : indécidable.

## 4. Le modèle contient-il la correction du transfert ?
**Non**, pour tous les grades de l'éducation qui ont une chaîne :
- maîtres auxiliaires A-D : aucun palier au 1/4/2007, **aucun palier mai 2011** (566 → 601 au 1/5/2012, sans les +56/+45/+38/+27) ; T3 2007 présent (31 / 25,5 / 21 / 14,5 ✓), 2008-2010 ✓, 2012-05 +35 ✓, 2013-01 +35 ✓.
- conseillers éducatifs : ISM 617/733/553 (2007-01) puis 756/886/665 (2010-01) et 826… (2013-01), alors que le traitement de base saute de M au 1/4/2007 (566,25 A2 ; 668,5 A1 ; 459,5 A3) : **double compte** ; cran 2011 absent ; +35 au 1/5/2012 absent (un seul palier 2013-01 de +70).
- **Attendu** (si M s'impute sur l'ISP, lecture 1 du lot, plafond « min(ISM ; M) ») : professeurs (A2) −340 au 2007-04-01 ; principaux (A1) −408 ; 2011-05-01 +56/+62 ; 2012-05-01 +35 ; 2013-01-01 +35 ; mais le texte ne ferme pas le bilan (résidu ci-dessus) : **à ne pas corriger avant d'avoir levé le résidu**. Pour MA : M à établir (catégorie ?), mais **le cran 2011 (56/45/38/27) est établi et manque**.
- Valeurs 2013-02-05 (lycées), 2013-06-07 (primaire), 2013-06-25 (surveillants) : barèmes statutaires, conformes à D. 2013-667 pour les lycées (573/623/642/717/807/693 ✓) ; primaire et surveillants non relus.

## Reports
- Lire OCR D. 2000-304 et D. 2001-1156 (JORT 13/2000 p. 460 ; JORT 43/2001 p. 1249-50 ; PDFs sans texte, non cherchés faute de temps) : ISP absolue des professeurs (principal hors classe / hors classe) en 2000-2001 → ancrer le niveau de départ réel et lever le résidu 31/32.
- Lire D. 2011-3318 (primaire), 3320 (conseillers éducatifs), 3321 (surveillants) ; D. 2013-2227 (primaire, JORT 46, p. 1781-83), D. 2013-2527 (surveillants, JORT 51, p. 1991-92) et refaire l'identité (maîtres, professeurs des écoles) ; D. 2009-1508 et 2010-527 (T2/T3 éducation).
- Barème absolu des conseillers éducatifs et des MA après 2012 (aucun trouvé).
- Date d'effet de D. 2013-667 (art. 3) ; échelon par échelon (ISM uniforme ?).
## Lacunes
- Aucun historique du modèle pour les enseignants du secondaire/primaire avant 2013 ; niveau 2010 du principal hors classe absent.
- D. 2011-3319/3320/3318 : arabe seul.
- Backlog à verser : `docs/notes/backlog-*.md` du dépôt (non écrit : lecture seule).

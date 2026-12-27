# Note documentaire — reports CNSS (26/12/2026, documentaliste fd093694)

Corpus : fascicules `~/data/policy-guides-sources/tunisia/legislation-pdfs/JORT/<année>/{fr,ar}/` (lecture seule),
notices `jort_cache.db`. Texte natif pour 1994, 1995, 2004 (2004 : couche décalée de +29, décodée) ; OCR tesseract
300 dpi, une page à la fois, pour 1988, 1990 et l'édition arabe 1995. Toutes les clés existent déjà dans
`references.json` (decret95-538, loi94-28, decret90-548, loi2004-71, loi88-38) : aucune référence nouvelle.

## 1. Faits sourcés (vérifiés)

### Décret n° 95-538 du 1er avril 1995 (JORT n° 30 du 14 avril 1995, p. 690-693) — clé `decret95-538`
- **Art. 28 (p. 693) : « Le présent décret entre en vigueur à compter du 1er janvier 1995. »** Effet rétroactif
  (signature 1er avril, publication 14 avril). Date d'effet des nouveaux taux AT et du transfert d'un point : 1/1/1995.
- Art. 1er (p. 690) : taux AT « fixé selon les secteurs d'activités » (0,60 % bureaux … 7,20 % industries extractives).
- Art. 2 (p. 691) : transfert d'un point du régime général (loi 60-30) au régime AT (loi 94-28) ; « **De ce fait les
  taux de cotisations des employeurs** affiliés à la caisse nationale de sécurité sociale, sont fixés comme suit »
  (0,50 % bureaux … 5 % extractives). Arabe (Ja03095, p. 691, OCR) concordant : « وتكون بذلك نسب اشتراكات أصحاب
  العمل المنخرطين بالصندوق القومي للضمان الإجتماعي على النحو التالي ». Le point transféré n'est pas réparti.
- Remarque : l'écart art. 1 → art. 2 n'est pas d'un point uniforme (bureaux 0,60 → 0,50 ; autres services
  0,90 → 0,60 ; extractives 7,20 → 5) ; les taux de l'art. 2 sont des taux employeurs nets du point transféré.
- Visas (p. 690) : loi 60-30 « notamment la loi n° 88-38 » ; loi 94-28 « notamment ses articles 7, 13, 16, 17, 18,
  81 et 90 ».

### Loi n° 94-28 du 21 février 1994 (JORT n° 15 du 22 février 1994, p. 308-318) — clé `loi94-28`
- **Art. 15 (p. 309) : « Tout employeur affilié au régime prévu par la présente loi est tenu de payer une
  cotisation à la caisse nationale. »** Aucune cotisation salariée n'est prévue.
- **Art. 16 (p. 310)** : « Sont fixés par décret les taux de cotisations dues en fonction des branches d'activité,
  et, le cas échéant, **la part de prélèvement à opérer au profit de ce régime, sur les cotisations au titre des
  régimes de sécurité sociale** gérés par la caisse nationale. » → base légale du point transféré par 95-538 art. 2.
- **Art. 91 (p. 316)** : nulle « toute convention aux termes de laquelle l'employeur opère sur le salaire de ses
  travailleurs des retenues pour la garantie de tout ou partie des risques mis à sa charge … ».
- **Art. 94 (p. 317)** : amende de 100 à 500 D contre l'employeur qui « aura opéré sur les salaires de ses
  travailleurs, des retenues pour couvrir l'assurance contre les risques mis à sa charge … lorsqu'il pratique
  l'auto-assurance ».
- Art. 17 (p. 310) : assiette = celle de l'art. 42 de la loi 60-30.

**Portée pour la décision 4 (AT salariée 0,2778 %)** : la cotisation AT propre est à la charge exclusive de
l'employeur (art. 15, 91, 94). Le point transféré, lui, est un *prélèvement sur les cotisations* du régime général
(art. 16), régime financé par les deux parties (art. 41 loi 60-30) ; aucun texte lu ne dit sur quelle part il est
pris. Les deux options restent ouvertes, mais (A) garder 13/18 du point à l'employeur et 5/18 au salarié est
cohérent avec « prélèvement sur les cotisations » (art. 16) ; (B) tout à l'employeur s'appuierait sur l'art. 15 et
sur « taux de cotisations des employeurs » (95-538 art. 2), qui visent toutefois les taux sectoriels, non le point.
Indécidable par les textes ; la reco A du backlog tient, avec ces citations en note.

### Loi n° 2004-71 du 2 août 2004 (JORT n° 63 du 6 août 2004, p. 2228-2230) — clé `loi2004-71`
- **Art. 15 (p. 2229)** : « Le taux de cotisation au titre du régime de base est fixé à 6.75% du salaire ou du
  revenu. Ce taux est réparti entre l'assuré qui a la qualité de salarié sur la base de 4% à la charge de
  l'employeur et 2,75% à la charge du salarié. L'assuré social travaillant pour son propre compte supporte la
  totalité du taux de cotisation. Le taux de cotisation supporté par le bénéficiaire d'une pension est fixé à 4%.
  L'assiette de cotisation ainsi que les différentes étapes de son application sont fixées par décret. »
- Art. 16 (p. 2229) : recouvrement par la CNRPS et la CNSS, transfert à la caisse (CNAM) par convention.
- Concorde avec le dispositif (6,75 % au terme, étapes par décret 2007-1406 art. 6).

### Loi n° 88-38 du 6 mai 1988 (JORT n° 33 des 13-17 mai 1988, p. 735 ; OCR pdf 3) — clé `loi88-38`
- Lue en entier (5 articles) : art. 1er remplace l'art. 52 al. 2-4 (allocations familiales limitées aux trois
  premiers enfants) et l'art. 61 al. 2 (allocation trimestrielle = 18 % / 16 % / 14 % de la rémunération
  trimestrielle plafonnée à 122 D) ; art. 2 : art. 110 (prescription 3 ans) ; art. 3 : art. 111 bis (action du
  salarié contre l'employeur, 1 an) ; art. 4 : amnistie des affiliations volontaires sous 6 mois ; art. 5 : art. 1er
  en vigueur au 1er janvier 1989, droits acquis maintenus.
- **Elle ne modifie pas l'art. 41 de la loi 60-30 (taux)** : à retirer des textes candidats pour les taux.
  Intérêt ailleurs : allocations familiales (plafond 122 D, 3 enfants, 1/1/1989).

### Décret n° 90-548 du 27 mars 1990 (JORT n° 24 du 6 avril 1990, p. 490-491 ; OCR pdf 22-23) — clé `decret90-548`
- Champ : **pêcheurs indépendants et petits armateurs** (loi 81-6, secteur agricole), pas le RSNA.
- Art. 1er (p. 490) : assiette = SMAG rapporté à 75 jours par trimestre.
- **Art. 2 (p. 490-491)** : « Le taux de cotisation prévu par l'article 30 de la loi sus-visée n° 81-6 … est
  reparti entre les régimes de sécurité sociale comme suit : 7,5% au titre du régime des pensions de vieillesse,
  d'invalidité et de survivants ; 4,5% au titre du régime des allocations familiales ; 3% au titre du régime des
  assurances sociales. » (total 15 %, sans AT).
- **Oui, ventilation par branche**, mais pour ce seul régime. Pour la décision 1 (RSNA), c'est un précédent de
  ventilation réglementaire en points par branche, non un texte applicable aux salariés non agricoles.
- Art. 3 : paiement trimestriel avant le 15 du mois suivant.

## 2. Références candidates
Aucune : toutes déjà présentes (`decret95-538`, `loi94-28`, `loi2004-71`, `loi88-38`, `decret90-548`).
```json
[]
```

## 3. Notions à glossaire
- Prélèvement au profit du régime AT (94-28 art. 16 ; terme arabe à relever, édition arabe non lue) ; « transfert d'un
  point » / « تحويل نقطة من الاشتراكات » (95-538 art. 2, ar. p. 691). Existant : `accident-du-travail`.

## 4. Lacunes
- Loi 94-28, éditions arabes des art. 15, 16, 91 non relues (Ja01594 scanné ; OCR à faire page à page).
- Loi 81-6 art. 30 (taux des pêcheurs, total 15 % ?) non lue : le total 15 % est déduit de 90-548, non vérifié.
- Éditions arabes de 2004-71 art. 15, 88-38, 90-548 non relues.
- Décret 2007-1366 (étapes de la loi 2004-71, JORT n° 47/2007 p. 1982-1983) non lu dans ce lot.
- Aucun texte lu ne dit sur quelle part (employeur / salarié) le point transféré est pris (décision 4 indécidable).

## 5. Recherches
Pas de fiche infructueuse : les cinq textes sont trouvés (notices jort_cache recid 90991, 112828, 110889, 114014,
93467). Correspondance pdf ↔ page : 1995 fr pdf 6/7/9 = p. 690/691/693 ; 1994 fr pdf 5/6/12/13 = p. 309/310/316/317 ;
2004 fr pdf 5 = p. 2229 ; 1988 fr pdf 3 = p. 735 ; 1990 fr pdf 22/23 = p. 490/491 ; 1995 ar pdf 7 = p. 691.

## Reports
- OCR arabe de 94-28 (art. 15, 16, 91), 2004-71, 88-38, 90-548 ; lecture loi 81-6 art. 30 ; décret 2007-1366.
- À verser au dispositif cnss.yml : date d'effet 1/1/1995 (95-538 art. 28) ; retirer 88-38 des candidats « taux ».

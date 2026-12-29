# Technologues — PR modéliste (openfisca-tunisia 0.201.58)

PR : https://github.com/openfisca/openfisca-tunisia/pull/643 (branche `tierc-technologues`, worktree /tmp/oft-techno, non fusionnée).

## Fait
- **IPET** (fichier `indemnite_specifique_mensuelle.yaml`, 73 échelons, 3 grades) : description/documentation précisent qu'il s'agit de l'IPET (D. 2001-2591 art. 2) ; nom inchangé.
- **Cran 1/5/2011** +80/+75/+69 (D. 2011-3327, JORT 85 du 8/11/2011, p. 2469-2470, tableau p. 2470 : relu, confirmé) posé et reporté sur toutes les valeurs postérieures. Références postérieures 2011-2025 vérifiées : crans D. 2015-462, 2016-1, 2019-209, 2019-1133, 2020-143, 2020-767, 2022-797, tous des majorations ; aucun barème absolu, pas d'arrêt.
- **Date 2010-01-01 corrigée** (texte lu) : D. 2010-1673 confirme la 3e tranche au 1/5/2010 (58/56/53, JORT 55, p. 1902-1903) ; le 1/1/2010 du modèle portait en fait le total des trois tranches (173/166/158 = D. 2008-4093 art. 1). J'ai donc posé les trois tranches à leur date : 1/5/2008 (57/55/52, JORT 3 du 9/1/2009, p. 125), 1/5/2009 (58/55/53, D. 2009-3217, JORT 88 du 3/11/2009, p. 3341), 1/5/2010. Niveau 2010 inchangé. Écart au mandat (déplacer la date seule) : justifié, les deux autres textes étaient lus.
- **Indemnité spécifique** : nouveau paramètre `enseignants_technologues/indemnite_specifique_technologues/{professeur_technologue,maitre_technologue,technologue}` (sans variable) : 2001-11-01 (183/166/140, D. 2001-2591 art. 2, effet art. 6 = 1/11/2001, p. 3944, relu par OCR), 2009-01-01, 2010-01-01, 2011-01-01 (D. 2009-911, p. 1020, les trois grades relus : le « non relu » du technologue est levé : 156/173/190), 2012-12-01 (D. 2013-1473 : 493/406/320, tableau p. 1449 relu), 2013-12-01 (723/586/450) et 2014-07-01 (963/776/590) marqués « probable » (lecture cumulée). 2002-2008 : valeur 2001 laissée, note « non lues ».
- Version 0.201.58, CHANGELOG.

## Contrôle
Attendu écrit avant (`/tmp/lot2007/techno/attendu-modele.csv`, 1 919 valeurs, 76 paramètres) ; ParameterNode rechargé : 0 écart. Tests test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés. Scripts (hors PR) : /tmp/lot2007/techno/{spec,apply,newparam,verif}.py. `ppg-align` non lancé (pas de guide technologues ici) : à faire côté repères.

## Question à signaler (non tranchée)
Transfert D. 2007-267 (visa D. 2001-2591) : IPET ou indemnité spécifique ? Le titre du décret dit « indemnités spécifiques » au sens générique ; le visa nomme le D. 2001-2591 sans distinguer ; la grille A1 (408 D) est comparée à l'IPET de 1021 D (le transfert à l'indemnité spécifique de 183 D en 2001, 209 en 2009, serait impossible : 408 > 209). Argument fort pour l'IPET, mais l'indemnité spécifique 2009 > 0 ne prouve rien dans un sens ni l'autre : elle est inférieure au transfert, donc le transfert ne peut pas avoir porté seulement sur elle. Le modèle garde l'imputation à l'IPET (documentée « probable »).

## Reports
- Lire D. 2002-1358, 2002-2839, 2003-1221, 2004-906, 2005-3217, 2006-1800, 2007-1037, 2008-4095 (chaîne de l'indemnité spécifique 2002-2008).
- Trancher cumul vs non-cumul de D. 2013-1473 (texte ou doctrine postérieurs).
- Avance D. 2008-229 (résorbée sur les tranches 2008) non modélisée.
- Texte 2014-2025 sur l'indemnité spécifique : aucun trouvé au catalogue.
- Lire D. 2013-4509 (statut) ; vérifier si l'indemnité spécifique est soumise à retenue pour retraite (D. 85-980).
- Lire T1/T2 2005-2006 de l'IPET (déjà au backlog du lot T3) : les 1/1/2004 et 1/1/2007 du modèle restent des dates conventionnelles.
- Date d'effet 2001-11-01 de l'IPET : confirmée par D. 2001-2591 art. 6 (les références nues « Décret 2001-2591 », « 2002-2841 », « 2005-3220 » du modèle restent sans page).

## Lacunes
- Texte de D. 2011-3327 : version française « traduction pour information » ; numéros de page déduits du pied de page de la traduction (concordent avec le sommaire).
- `official_journal_date` non posé (dates de JO citées dans les titres de référence).

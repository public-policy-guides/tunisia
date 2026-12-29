# Lot D. 2007-267 — PR EPS (0.201.56), compte rendu modéliste
PR : https://github.com/openfisca/openfisca-tunisia/pull/641 (branche tierc-d2007-267-eps, worktree /tmp/oft-lot2007eps, non fusionnée).

## Fait
- A : 5 grades (prof. EPS, principal EPS, principal J&S, hors classe J&S, principal hors classe J&S), tous échelons (uniformes, vérifié). Chaîne : tranches du 1er mai 1996-2007 (chaine.csv), 2007-04-01 = niveau 2006 − M, 2007-05 = + T3 − M, 2008-2010 (+46/+46/+47 ; +51×3), 2011-05-01 +56/+62, 2012-05-01 +35, 2013-01-01 +35. Barème absolu (2014-07-11, il n'est PAS au 2016-01-26 dans ce modèle) inchangé. Valeurs nettes 2013-01 : 542 / 592 / 610 / 685 ; barème 573 / 623 / 642 / 717 : résidu +31/+32 dit en note au palier 2014-07-11 et en note de fichier.
- Ancrages sans texte remplacés (1998-10-27 ; 1999-10-22) ; le 2000-09-15 des hors classe est conservé (hors classe = prof +50, PHC = principal +75, D. 2000-2491/304).
- B : MA A-D, +56/+45/+38/+27 au 2011-05-01 (D. 2011-3319) reporté sur toutes les valeurs postérieures (aucun barème absolu : tout est cumulatif) ; +35 de 2012 et 2013 déjà présents (vérifié).
- Références par date (décret, JORT, page), notes, version 0.201.56, CHANGELOG.

## Contrôle
/tmp/lot2007/eps/attendu.csv (6 288 lignes) écrit avant (attendu.py, indépendant d'apply.py) ; rechargement ParameterNode : 0 écart (verif.py). Tests test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés.

## Décisions
1. Séries EPS/principal J&S étendues à 1996-05-01 (niveau 1995 non posé en valeur) ; principal J&S ancré 1999-10-22 remplacé par la chaîne depuis 1996 (existence du grade avant 1999 non établie).
2. Hors classe : catégorie A2 (M 340), principal HC : A1 (408), selon la consigne.
3. 2008-05-01 / 2009-05-01 : « à confirmer » dans les références.
4. Références antérieures 2004/2007/2010 (D. 2002-2827, 2005-3292, 2008-4105) remplacées par les textes exacts des tranches.
5. Pas de `ppg-align` lancé.

## Reports
- Entrée en vigueur de D. 2014-2438 (2014-07-11 = publication) ; dates d'effet 2008/2009 ; D. 2013-666/667 pour le résidu ; M' (309/376 ?) ; ppg-align côté repères ; date 2000-09-15 des hors classe sans texte ; D. 2011-4836 (métiers du sport) non traité ; grades EPS hors périmètre (maîtres principaux, J&E) non traités ; notes de fichier non triées par date (cosmétique).
## Lacunes
- Texte D. 2011-3344 / 3319 arabe seul (pas de href) ; base 2004 non revérifiée au texte (PDF illisibles) mais la chaîne recoupe les globaux ; D. 2008-4105, 2009-3222, 2010-1315 non relus par moi ; références 1996-1999 sans href.

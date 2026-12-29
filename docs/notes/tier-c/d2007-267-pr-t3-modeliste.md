# Lot D. 2007-267 — PR T3 (openfisca-tunisia 0.201.55), compte rendu modéliste

PR : https://github.com/openfisca/openfisca-tunisia/pull/640 (branche `tierc-d2007-267-t3`, worktree /tmp/oft-lot2007t3, non fusionnée).

## Fait
- 75 grades modifiés (18 corps, tous échelons ; 78 listés − 3 déjà corrigés en PR a). Tous échelons d'un grade portent les mêmes valeurs (vérifié par assertion) ; valeur « à terme » à `date_modele` = csv et valeur précédente = `valeur_avant` (vérifié pour les 78).
- Règle : 04-01 = à terme − T3 − M ; date T3 = à terme − M ; palier `date_modele` = à terme − T3 si < 04-01 ; autres valeurs > 04-01 : − M ; nulles inchangées. Références D. 2007-267 + décret T3 sur chaque date posée/déplacée ; D. 2007-267 seul sur les crans postérieurs corrigés (T3 sans objet) ; note de fichier « Lot D. 2007-267 PR T3 (0.201.55), probable » ; références d'origine du 2007-12-31 déplacées avec la valeur.
- Médecin major : D. 2011-1093 (2011-08-03, « restatement absolu » 2358) signale un barème absolu → valeurs ≥ 2011-08-03 inchangées.
- analyste, architecte, conseiller éducatif (PR a) : contrôlés, conformes (0 écart ; leur valeur d'origine reconstituée donne exactement la règle).
- Version 0.201.55, CHANGELOG.

## Contrôle
`/tmp/lot2007/c/t3-attendu.csv` écrit avant (33 883 lignes, 78 grades × échelons × dates). Rechargement ParameterNode : 33 883 valeurs comparées, **0 écart**. Tests test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés (69 s). Scripts : /tmp/lot2007/c/{plan,apply,verif,ymlio}.py (hors PR ; sérialisation PyYAML calée sur le style existant).

## Décisions
1. Règle (ii) appliquée telle quelle (palier à `date_modele` seulement si < 04-01) : identique à PR a. Argument : pour les corps datés 2007-05-01 / 2007-12-31, laisser `valeur_avant` jusqu'au 04-01 est cohérent avec le modèle ; mais la T2 (date inconnue, 2006) n'est alors pas posée, d'où un saut valeur_avant → à terme − T3 au 04-01 (ex. délégué adjoint : 472 → 159,5). Plus juste : lire T1/T2 et poser un palier T2 pour tous (rapporté).
2. Médecin major : arrêt au barème absolu 2011 ; ambiguïté net/brut du transfert non tranchée (question de la PR).
3. T3 ajouté en référence seulement sur dates posées/déplacées/palier T3 (pas sur les crans postérieurs).
4. URL des fascicules JORT 2007 sur le schéma pist.tn déjà utilisé (Jo0NN2007.pdf), non rouvertes une à une.

## Reports
- Lecture de T1/T2 (D. 2005-31xx, 2006-17xx/18xx) : paliers T2 datés ; dates 2010-12-31 (CPF, délégués, psychologues, rédacteurs) à contrôler ; 2007-04-01 « probable ».
- `ppg-align` modèle ↔ guide non lancé sur ces 75 grades (budget) ; à faire côté repères.
- Grades du décret absents du modèle : ingénieur divisionnaire, analyste principal, mécanographe, médecin spécialiste major.
- Pharmaciens, vétérinaires (CUMUL_LACUNAIRE), CRAN_PUIS_ABSOLU_2014 : hors PR.
- Test YAML de formule non ajouté (aucune formule ne lit ces paramètres).

## Lacunes
- T1/T2 non lues ; rattachement du supérieur agricole au D. 2007-1038 (probable) ; D. 2011-1093 (nature du restatement) ; barème absolu éventuel après 2011 pour d'autres corps non repérable par mots-clés des références ; imputation entière du transfert (probable).

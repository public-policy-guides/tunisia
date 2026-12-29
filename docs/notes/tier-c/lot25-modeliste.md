# Lot 25 — compte rendu du modéliste

PR : https://github.com/openfisca/openfisca-tunisia/pull/636 (branche `tierc-lot25`, 0.201.51, CI lancée, non fusionnée).

## Fait
- 403 lignes des CSV 25a/25b appliquées (7 sur 410 non posées, voir Reports) ; **4 878 valeurs** (échelon × date) relues sur le modèle rechargé : **0 écart**.
- Inspection pédagogique : 6 grades, chaîne 2002-2018 (y compris −408 D au 1/4/2007, D. 2007-267), valeurs 2015-2018 et relèvements ≥ 2019 (+160 D ; IG : 1408 au lieu de 1658, −90 D sur 2019-2025). Notes « probable » (lecture (i)).
- Conseillers des services publics : chaîne 1998-08-21 → 2013-01-01 (17 paliers), −408 D au 1/4/2007 ; niveau absolu probable.
- Animateurs culturels : 4 nouveaux grades (index, `traitement_de_base` 25 échelons, ISM 25 échelons ; label_ar, références par date, notes) ; « hors classe » et « principal hors classe » passés à 25 échelons au 2017-01-17 (traitement de base niveau n = échelon n ; ISM des échelons 21-25 = valeur de l'échelon 20) ; note sur l'absence de texte du +35 D de 2013 ; référence 2017-01-01 corrigée (texte FR de 2017-69, pages).
- J&S : nouveau nœud `enseignants_education_physique_jeunesse_sports/indemnite_specifique_mensuelle_distincte/{regime_education,regime_jeunesse_sports,regime_instituts_superieurs}/montant_mensuel` (10 valeurs). Paramètres seuls.
- Variables énumérant les grades : aucune dans le code (`grep` : rien hors CHANGELOG) ; rien à compléter.
- Tests : `test_fichiers_parametres`, `test_parameters`, `test_parametres_lisibles` : 5 passés (aucun test ne lit ces paramètres).

## Décisions à relever
- Date des 4 nouveaux grades : 2017-01-17 (publication, aucune date d'effet énoncée), conformément au CSV ; en revanche les 5 grades existants gardent le palier au 2017-01-01 (décision lot 24). Résultat : un nouveau grade à 913 D vs un ancien à 862+ au 1er janvier : écart de conception, à valider.
- IG : ligne 2017-03-10 posée à 1468 (= valeur du 2017-01-01) : date sans rupture, conservée pour la référence du barème 2017-347.
- J&S : feuille 3 nommée `regime_instituts_superieurs` (structure de la note 25b) et non `regime_isspe_isse` (chemin du CSV) ; `montant_mensuel` dans chaque régime.
- Échelons 21-25 de l'ISM des grades « hors classe » : valeur de l'échelon 20 (probable ; aucun texte ne différencie).
- Mise en forme : les fichiers touchés sont réécrits par un émetteur YAML (indentation des listes `order` non modifiée dans les `index.yaml` existants, qui ne sont pas touchés) ; fin de fichier avec saut de ligne.

## Reports
- **Indécidable, non posé** (lignes à valeur vide) : inspecteur principal de la vie scolaire 2017-03-10, 2017-04-01, 2018-04-01 ; conseillers échelon 1 au 2014-04-01 ; cadres des métiers du sport (régime J&S, 2016-01-05).
- Inspecteur principal de la vie scolaire : valeurs ≥ 2019 du modèle (basées sur 915) laissées en l'état → incohérentes avec la chaîne 2017 (1214) ; à trancher.
- Conseillers : échelon 1 reste à 806 après 2013-01-01 (valeur de 2013 sans texte).
- Création du rang « expert » (1658 D, D. gouv. 2017-347/348) ; reclassement des agents en 2017 (échelon k → k+5) non modélisé.
- Pas de variable ni formule lisant l'ISM distincte J&S (cumul avec l'ISM sujétions : probable).
- Guide : cliché 2017-347/349 = 1/7/2016 ; transfert −408 D de 2007 ; 4 grades émérites ; ISM distincte J&S.
- Autres corps de l'éducation : le transfert de 2007 (D. 2007-267) n'a pas été testé (lots 23-24).

## Lacunes
- Aucune source indépendante : crans 2017-2018, relèvements ≥ 2019, +35 D de 2013 (animateurs), niveaux 1998-2014 des conseillers.
- Arrêtés fixant les postes J&S non trouvés ; dates d'effet de 2017-69 et de 2015-2719 non énoncées.
- Pages à confirmer (notes 25a) : D. 2000-1198, 2007-1664, 2005-3212, 2008-4099, 2010-525.

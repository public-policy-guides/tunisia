# Lot D. 2007-267 — PR a (openfisca-tunisia 0.201.52)

PR : https://github.com/openfisca/openfisca-tunisia/pull/637 (branche `tierc-d2007-267-a`, non fusionnée).

## Fait
- 40 fichiers `indemnite_specifique_mensuelle.yaml`, tous échelons : 6 corps CRAN_PRECIS_ANNUEL (32 grades : conciliation 3, règlements municipaux 4, greffe TA 8, Cour des comptes 8, ordre judiciaire 8, maîtres auxiliaires 4 ;) + 8 grades de l'échantillon hors de ces corps ou recoupés (analyste, architecte, conseiller éducatif, auxiliaire santé publique, pharmacien biologiste ; huissier, attaché, maître aux. A recoupés avec la règle : valeurs identiques, assertion vérifiée).
- Règle : 2007-04-01 = dernière valeur avant − M ; valeurs ≥ 2007-04-01 − M ; valeurs nulles (extinction) laissées.
- Chaque date posée ou corrigée : référence D. 2007-267 ajoutée (liste si une référence existait) ; note de fichier au 2007-04-01.
- Contrôle : `pr-a-attendu.csv` écrit avant les YAML (23 629 lignes) ; rechargement ParameterNode : 0 écart. Tests : test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés. Version 0.201.52, CHANGELOG.
- Valeurs clés : huissier 96,25 (2007-04), 110,75 (2007-07) … 916,75 (2025) ; attaché 167 / 191,5 … ; maître aux. A 56 / 87 … 1156 ; analyste 598 (2007-01), 258 (04), 289 (07), 428 (2010) … ; conseiller éducatif 586, 246, 277, 416 … ; auxiliaire santé 113,25, 129,75 …

## Décisions à relever
1. Conciliateurs (3 grades) : dernière valeur avant = 2004-07-01 (452 / 452 / 462), tranches 2005-2006 absentes ; palier 2007-04-01 posé comme demandé (44 / 44 / 54 ; 2007-07-01 : 136 / 136 / 146) mais **valeur périmée, à contrôler** (signalé dans la note de fichier et en question ouverte de la PR). Option : retirer ce palier tant que 2005-2006 ne sont pas reconstitués.
2. Aucun barème absolu postérieur trouvé dans les références des 6 corps (grep « barème/absolu » : seule mention = « montants absolus » des crans, Cour des comptes). Corrections donc poussées jusqu'à 2025. Cour des comptes : note du modèle « dates des tranches postérieures à 2001 à contrôler ».
3. Échantillon : valeurs appliquées telles quelles, y compris 2007-01-01 (analyste 598, architecte 598, conseiller 586) et paliers de T3 ajoutés (2007-05-01 / 2007-07-01).
4. Imputation entière du transfert sur l'ISM : « probable » (tel quel dans les notes).

## Non posé (indécidable)
adjoint_technique 2007-04-01 ; administrateur_conseiller_du_service_social 2007-04-01 et 2010-07-01 ; pharmacien_biologiste 2007-04-01. Lignes inchangées (adjoint 2020-01-10 727, service social 2013 438) : rien.

## Reports
- PR b : corps CRAN_TERME (20), CUMUL_LACUNAIRE (5), CRAN_PUIS_ABSOLU_2014 (3) ; reconstitution des paliers 2000-2012 (cadres techniques, service social, pharmaciens).
- Dates T3 (28 corps) et tranches 2005-2006 non lues.
- Aucun test YAML de formule ajouté (aucune formule ne lit ces paramètres).

## Lacunes
- Valeur d'avant des conciliateurs ; D. 2007-268 annexes (catégories déduites du modèle) ; applicabilité du transfert aux maîtres auxiliaires (visa indirect D. 77-463) ; test de non-régression par année non concerné.

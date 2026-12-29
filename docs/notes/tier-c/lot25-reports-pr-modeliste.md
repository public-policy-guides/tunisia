# Lot 25r — compte rendu du modéliste
PR : https://github.com/openfisca/openfisca-tunisia/pull/644 (branche `tierc-lot25-reports`, 0.201.59, non fusionnée, CI à attendre).
Contrôle : `/tmp/lot25r/attendu-modele.csv` (1 748 valeurs, écrit avant modification), ParameterNode rechargé : 0 écart. Tests `test_fichiers_parametres`, `test_parameters`, `test_parametres_lisibles` : 5 passés.

## Fait
1. IPVS (22 échelons, valeur uniforme, identique à l'inspecteur principal : cohérent) : de 2017-03-10 à 2025-01-01, 10 valeurs 1214, 1264, 1314, 1404, 1444, 1494, 1584, 1684, 1784, 1884 (recopiées de l'inspecteur principal ; 1005–1485 supprimées) ; références par date, note « probable … Q349 b ».
2. Conseillers, échelon 1 : de 2014-04-01 à 2025-01-01, 806, 856, 916, 966, 1026, 1076, 1126, 1216, 1306, 1406, 1506, 1606. Échelons 3-5 ≠ échelon 2 dans le modèle (2020-01-01 : 1420 contre 1306 ; ensuite 1532… contre 1406…) : j'ai pris l'échelon 2, anomalie notée dans le fichier, non corrigée.
3. Animateurs, professeur principal hors classe, échelons 21-25 : palier 2013-01-01 (717) supprimé ; 1re valeur au 2017-01-17. Le professeur hors classe n'en avait pas.

## Reports
- Grade « inspecteur général expert » (16 échelons) à créer ; cadres des métiers du sport (ISM distincte J&S, régime J&S 2016-01-05) ; chaîne conseillers avant 1998 (écart 196-284 D) ; transfert 2007 des autres corps.
- Anomalie conseillers 2020 (1306 / 1420) à trancher au texte (D. gouv. 2019-1133).
- Guide : à aligner (`ppg-align`) — non lancé ici (dépôt guide non visé par la consigne).
## Lacunes
- Aucun texte de reclassement des IPVS ; aucun texte autorisant l'échelon 1 des conseillers après 2014 (ni sa suppression) ; +35 D de 2013 des animateurs sans texte propre.
- Mise en forme : fichiers réécrits par un émetteur YAML (aller-retour vérifié identique avant édition).

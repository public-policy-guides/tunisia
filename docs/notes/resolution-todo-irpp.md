# Résolution des TODO « source » du chapitre impôt sur le revenu

Chapitre : `site/fr/fiscalite/_impot_revenu.qmd` (30 TODO de catégorie `source` dans `docs/notes/todo-fiscalite.csv`, et non 31 : le CSV en compte 30 pour ce fichier). Aucun `.qmd` modifié. Date de rédaction : séance de recherche unique, budget 75 min ; les TODO non instruits sont marqués **non instruit (budget)**, ce qui n'est pas une preuve d'absence de règle.

Sources utilisées : corpus local `~/projets/PDFs-legislation-tunisie` (`jort_cache.db`, `PDFs/JORT/<année>/fr|ar`, `markdown_output/Notes_Communes`, `markdown_output/Code_de_lIRPP_et_IS_20xx.md`), outil JORT (catalogue). Les pages citées pour les textes lus par `pdftotext` sont celles des en-têtes de page extraits ; marquées « page à confirmer à l'image » quand l'ordre des colonnes laisse un doute.

## Synthèse

| Ligne | Statut lot 1 | Statut lot 2 (24/12/2026) |
|---|---|---|
| 290 (articulation des minima) | partiellement résolu | non repris |
| 455 (NC sur art. 36 LF 2025) | **résolu** : NC n° 3/2025 | — |
| 708, 810 (ii), 1806 (origine 60 %) | **résolu** (reste 2017) | non repris |
| 518 (inventaire notes barèmes) | **résolu** | — |
| 562 (LF 2026 art. 56, éd. française) | **résolu** | — |
| 681 (art. 42) | **résolu** (consolidation) | — |
| 718 (contribution au budget de l'État) | **résolu par identification** | — |
| 1635 (États à régime privilégié) | **résolu** | — |
| 1315 (déduction sous 10 000 D) | vérifié (seuil) ; procédure indécidable | non repris |
| 154 (contribution personnelle d'État) | non instruit | non instruit (OCR faisable) |
| 453 (autres lectures de la réforme) | non instruit | non instruit |
| 941/935 (annexes III, « chaque équipe ») | non instruit | indécidable (annexes absentes du code 1990 local) |
| 1144/1135/1138 (produit du forfait) | non instruit | non instruit |
| 1175/1169 (auto-entrepreneur) | partiel | **partiel** : aucun décret d'application au JORT 2020-2026 (texte intégral) |
| 1207/1201 (intérêts courus, DL 2020-30) | indécidable | **partiel** : pas de règle transitoire ; lecture « au paiement » probable, non attestée |
| 1222/1216 (revenus de placement 1969-1987) | non instruit | non instruit |
| 1254/1273/1285 (rapports BCT) | non instruit | non instruit |
| 1277/1271 (1re déduction CEA) | non instruit | **partiel** : texte lu ; revenus 1999 en droit (dépôts de fin décembre), 2000 en pratique ; NC 25/2000 absente |
| 1343/1337 (contexte 2020-2021) | non instruit | non instruit |
| 1421/1415 (population couverte) | non instruit | non instruit |
| 1442/1436 (plafond 1 500 D) | indécidable | **partiel** : art. 30 lu (OCR) ; sous-plafond 1 000 D ; revenus 1992 probables |
| 1538/1532 (plafond 50 000 D) | non instruit | **partiel** : art. 4 lu ; pas de clause d'application ; revenus 2011 probables |
| 1591/1585 (FCP 2002) | à traiter côté modèle | **résolu** : LF 2002 art. 21 + NC 45/2002 ; ligne de tableau proposée |
| 1593/1587 (SICAV, loi 2005-59) | partiel | **résolu** : NC 45/2002, loi 88-92 art. 21 ; coquille 2004 confirmée |
| 1727/1722 (CSS LF 2025 et 2026) | non instruit | **résolu** : rien en LF 2025 ; LF 2026 art. 87 prolonge à 2026 |
| 810 (i)/804 (art. 16 LF 2019) | non instruit | non instruit |
| 1893/1888 (clés bibliographiques) | non instruit | **résolu** (existence) ; Zotero non contrôlé |

---

## L. 154 — Tarifs de la contribution personnelle d'État avant 1962, 1967-1979, 1983-1986
- **Question** : tarifs manquants (avant 1962 ; LF 1967-1979 ; texte éventuel entre 1983 et 1986).
- **Réponse** : **indécidable** dans le budget. Pistes : `jort_cache.db` filtré sur `titre like '%loi de finances%'` pour 1966-1979 (les fascicules 1960-1985 du corpus n'ont pas de couche texte exploitable → OCR requis, cf. TODO) ; code de la contribution personnelle d'État et des impôts cédulaires de 1959-1960 (non cherché).
- **Statut** : non instruit (budget). **Proposition** : aucune insertion ; conserver le TODO.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (budget, priorité basse). Faisabilité vérifiée : l'OCR `tesseract -l fra` à 300 dpi rend lisibles les fascicules JORT sans couche texte (essai concluant sur le JORT n° 90/1991, voir L. 1442) ; le dépouillement des LF 1967-1979 est donc possible, mais long (une loi de finances par an, sans index des pages).
- **Proposition** : conserver le TODO.

## L. 290 — Articulation de l'art. 12 bis de la loi n° 89-114 et de l'art. 44 § II du code
- **Réponse** : les deux dispositifs ne sont **pas** deux planchers de même nature. L'art. 12 bis de la loi n° 89-114 (loi de promulgation, hors code) fixe un minimum d'impôt exprimé en fraction de l'impôt théorique pour les contribuables qui utilisent des déductions/avantages (« sous réserve de… »). L'art. 44 § II du code est un minimum assis sur le chiffre d'affaires. Les notes communes rapprochent les deux sans les cumuler : la NC n° 3/2025 énumère « le minimum d'impôt calculé sur la base du chiffre d'affaires réalisé ou le minimum du minimum … ou le minimum d'impôt dû dans le cas de bénéfice d'avantages et d'exonérations fiscales prévu à l'article 12 bis », ce qui les traite comme des cas de minimum distincts. **L'ordre d'appréciation et le cumul ne sont pas établis par un texte lu** : indécidable en l'état.
- **Chiffre d'affaires d'origine mixte depuis LF 2014 art. 48** : NC n° 1/2014 (« article 48 de la loi n° 2013-54 du 30 décembre 2013 ») : 0,2 % s'applique au chiffre d'affaires réalisé « au titre de l'année 2013 et des années ultérieures » ; 0,1 % vise l'exportation et certaines catégories. Le texte lu ne dit pas comment ventiler un chiffre d'affaires mixte : **indécidable** (pas de règle lue ; pratique non observée ≠ absence de règle). Piste : NC n° 1/2014, section « mixte », à lire en entier.
- **Référence** : NC DGI n° 3/2025 (art. 36 LF 2025), § I ; NC n° 1/2014 ; code IRPP-IS consolidé 2025, art. 44 § II.
- **Statut** : partiel (distinction vérifiée ; articulation non vérifiée).
- **Proposition** : remplacer le TODO par : « Les deux minima sont de nature différente et ne se confondent pas : le premier plafonne l'effet des avantages par le bas de l'impôt théorique (article 12 bis de la loi n° 89-114), le second s'applique au chiffre d'affaires (article 44 § II) ; la doctrine administrative les énumère comme deux cas de minimum distincts [@dgi-nc-3-2025] ; l'ordre dans lequel ils s'apprécient lorsqu'ils concourent n'est pas précisé par les textes lus. »

## L. 453 — Autres lectures de la réforme du barème (doctrine, organisations internationales, UGTT/UTICA)
- **Réponse** : non instruit (budget) ; relève du bibliographe (sources secondaires). Aucune affirmation produite.
- **Statut** : non instruit. **Proposition** : aucune.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (question de doctrine, hors priorité du lot 2). **Proposition** : conserver le TODO.

## L. 455 — Notes communes DGI sur l'art. 36 de la LF 2025
- **Réponse** : **Note commune n° 3/2025**, « Commentaire des dispositions de l'article 36 de la loi n° 2024-48 du 09 décembre 2024 portant loi de finances pour l'année 2025, relatives à l'allègement de la charge fiscale des individus et au renforcement de l'équité fiscale » (fichier `Notes_Communes/Note_Commune_N03__…2024-48…`). Contenu lu : nouveau barème à huit tranches (0 % jusqu'à 5 000 D ; 15 % ; 25 % ; 30 % ; 33 % ; 36 % ; 38 % jusqu'à 70 000 D ; 40 % au-delà) en remplacement du barème en cinq tranches (0 / 26 / 28 / 32 / 35 %) ; « s'appliquent aux revenus réalisés à partir du 1er janvier 2025 ». Le résumé donne la justification administrative en une phrase : poursuite de la réforme fiscale, équité, progressivité, pouvoir d'achat des catégories à faible et moyen revenu. Il n'y a **pas** d'exposé détaillé au-delà de ce résumé ; l'exposé des motifs parlementaire reste à chercher (non fait).
- **Référence** : DGI, note commune n° 3/2025 (date de signature non lue dans le fichier ; n° et année lus à l'en-tête). URL jibaya.tn non vérifiée.
- **Statut** : vérifié (contenu) ; date de la note et URL non vérifiées.
- **Proposition** : « La note commune n° 3/2025 de la Direction générale des impôts justifie la réforme par la poursuite de la réforme fiscale, le renforcement de l'équité, l'adoption de la progressivité de l'impôt et l'amélioration du pouvoir d'achat des catégories à faible et moyen revenu [@dgi-nc-3-2025]. » (clé à créer par le bibliographe.)

## L. 518 — Collection complète des notes communes de barèmes agricoles (art. 24)
- **Réponse** : inventaire des **61** notes « Barème applicable à la campagne … » présentes dans le corpus Notes_Communes (de la campagne 2000/2001, revenus 2001, à 2022/2023, revenus 2023). Tableau (année de revenus × spéculation ; numéro/année de la note) :

| Revenus | céréalière | oléicole | viticole | agrumicole |
|---|---|---|---|---|
| 2001 | 50/2002 | 47/2002 | 49/2002 | 48/2002 |
| 2002 | 37/2003 | 38/2003 | 39/2003 | 36/2003 |
| 2003 | 36/2004 | 37/2004 | 38/2004 | 35/2004 |
| 2005 | (n° illisible, voir fichier) | 18/2006 | 20/2006 | 21/2006 |
| 2007 | 30/2008 | — | — | — |
| 2008 | 21/2009 | 22/2009 | 20/2009 | 23/2009 |
| 2009 | 28/2010 | 30/2010 | 29/2010 | 27/2010 |
| 2010 | 18/2011 | 20/2011 | 19/2011 | 17/2011 |
| 2011 | 18/2012 | 21/2012 | 19/2012 | 20/2012 |
| 2012 | 24/2013 | 27/2013 | 25/2013 | 26/2013 |
| 2013 | 16/2014 | 18/2014 | 15/2014 | 17/2014 |
| 2017 | 32/2018 | 42/2018 | 52/2018 | 26/2018 |
| 2019 | 17/2020 | 15/2020 | 16/2020 | 18/2020 |
| 2020 | 15/2021 | 18/2021 | 17/2021 | 16/2021 |
| 2021 | 22/2022 | 19/2022 | 21/2022 | 20/2022 |
| 2023 | (n° illisible, voir fichier) | — | (n° illisible, voir fichier) | (n° illisible, voir fichier) |

Lacunes de la collection locale : revenus 2004, 2006, 2007 (hors céréalière), 2014, 2015, 2016, 2018, 2022 ; note oléicole revenus 2023 sous « N17/2024 » (nom de fichier sans accent) ; la NC n° 15/2026 (oléicole, édition arabe seule, citée par le chapitre) n'est pas dans le corpus Notes_Communes. L'inventaire a été fait sur le titre du fichier ; les numéros 2018 (32, 42, 52, 26/2018) sont ceux lus dans l'en-tête et non ceux du nom de fichier. Les URL jibaya.tn n'ont pas été vérifiées (non instruit).
- **Statut** : vérifié (existence locale) ; complétude non établie.
- **Proposition** : remplacer le TODO par : « Les barèmes de l'article 24 sont publiés campagne par campagne par notes communes de la DGI (au moins 61 notes disponibles de 2002 à 2024 pour les revenus 2001 à 2023, quatre spéculations : céréales, olives, vigne, agrumes). » ; verser le tableau en annexe documentaire.

## L. 562 — Art. 56 LF 2026 : édition française du JORT n° 148 du 12 décembre 2025
- **Réponse** : la loi de finances pour 2026 est la **loi n° 2025-17 du 12 décembre 2025** (JORT n° 148 du 12 décembre 2025 ; p. 4257-4258 pour les derniers articles dans le catalogue). Le fichier `PDFs/JORT/2025/fr/Jo1482025.pdf` est **octet pour octet identique** au fichier arabe `ar/Ja1482025.pdf` (MD5 1878c6a58196e724161de5e675cc74d8, 8 775 232 octets) : aucune édition française distincte n'est au corpus. Le fichier `Lois_de_Finances/Loi_des_Finances_2026_disponible_en_langue_arabe_uniquement.pdf` le confirme par son nom. Confirmation sur l'édition française : **impossible à ce jour** ; ne pas attendre de page française.
- **Statut** : vérifié (absence d'édition française au corpus) ; contenu de l'art. 56 non relu ici.
- **Proposition** : remplacer le TODO par : « Article 56 de la loi n° 2025-17 du 12 décembre 2025 (lu dans l'édition arabe, JORT n° 148, 12 décembre 2025 ; l'édition française n'est pas encore publiée) » — la mention d'attente devient une mention d'état.

## L. 681 — Art. 42 et annexe I après 1990 ; renvoi aux art. 43 et 61
- **Réponse** : le code consolidé 2025 (DGI) porte l'art. 42 (I à IV) **sans aucune mention « Modifié Art … »** — alors que les modifications sont marquées partout ailleurs dans la même consolidation — et les millésimes 2019-2023 sont identiques sur ce point (non comparé mot à mot). Conséquence : art. 42 non modifié depuis le code de 1990 d'après la consolidation DGI. Le renvoi aux art. 43 et 61 n'est **pas textuel** dans l'art. 42 : c'est le titre de sous-section « 2. Évaluation selon les dépenses personnelles, ostensibles et notoires et selon l'accroissement du patrimoine » qui introduit l'art. 43 (méthode des dépenses/accroissement du patrimoine) ; l'**art. 61 est abrogé** par l'art. 7 de la loi n° 2000-82 du 9 août 2000 (code des droits et procédures fiscaux). Le contenu de l'annexe I n'a pas été relu.
- **Statut** : vérifié sur consolidation (rang 2) ; non recoupé sur JORT.
- **Proposition** : « Le texte consolidé de l'article 42 ne porte aucune mention de modification depuis le code de 1990. L'évaluation selon les dépenses personnelles ou l'accroissement du patrimoine relève de l'article 43 ; l'ancien article 61 sur ce sujet est abrogé depuis la loi n° 2000-82 du 9 août 2000 (art. 7). »

## L. 708 et 810 (ii) et 1806 — Art. 12 bis : véhicule du taux de 60 %, série des taux
- **Réponse (série lue au JORT, pdftotext des fascicules français)** :
  1. **Loi n° 96-113 du 30 décembre 1996 (LF 1997), art. 23** : « Les personnes physiques bénéficiaires d'exonérations fiscales sont soumises à un impôt minimum égal à **45 %** de l'impôt dû sur le revenu global compte non tenu desdites exonérations » ; l'art. 22 voisin fixe à 15 % le taux minimum de l'impôt sur les sociétés des bénéficiaires d'exonérations. JORT n° 105 du 31 décembre 1996, p. 2579 (page à confirmer à l'image ; art. 30 en p. 2580). Le texte indique « modifiées comme suit » : il existait donc une rédaction antérieure de l'art. 12 bis, non retrouvée (la NC n° 7 « Avantages fiscaux » mentionne aussi un minimum de base à 30 % pour les personnes physiques et 10 % pour les sociétés, hors régimes de réinvestissement : à dater).
  2. **Loi n° 97-88 du 29 décembre 1997 (LF 1998), art. 62** : « Le taux de l'impôt minimum prévu par les articles 12 et 12 bis … est relevé à partir du **1er janvier 1999** respectivement à **20 % et 60 %** » (20 % pour l'art. 12, sociétés ; 60 % pour l'art. 12 bis, personnes physiques). JORT n° 104 du 30 décembre 1997, p. 2440 (page à confirmer à l'image). **C'est l'origine du taux de 60 % et sa date d'entrée en vigueur : 1er janvier 1999.**
  3. Le taux de 60 % est ensuite lu dans les notes communes DGI sur la LF 2002 (n° 51), la LF 2003 (n° 35 et 15), la LF 2006 (n° 16), la LF 2007 (n° 33), la loi n° 2007-69 (n° 17), la loi n° 2010-58 (n° 10) et la LF 2017 (n° 6) — années de publication des notes non relevées : il vaut donc sans interruption de 1999 à 2017 d'après ces notes (vérification d'absence de modificatif intermédiaire : non faite sur le JORT).
  4. **45 %** : réapparaît dans la NC n° 2/2018 (art. 27 LF 2018, comptes épargne pour l'investissement : « minimum d'impôt égal à 45 % de l'impôt dû sur le revenu global … article 12 bis »), puis la NC n° 1/2021 (citée par le chapitre, non relue ici) et **NC n° 3/2025** (art. 36 LF 2025 : « fixé à 45 % de l'impôt dû sur le revenu global compte non tenu desdits exonérations et avantages ») : 45 % **vaut toujours en 2025** (le paramètre « 45 % à partir de 2020 » du modèle est donc à reprendre : l'abaissement date de 2017, non de 2020). Le texte qui l'a ramené de 60 % à 45 % n'a pas été lu : le chapitre indique loi n° 2017-8, art. 23, effet « à partir du 1er avril 2017 » ; le fichier arabe local de la loi 2017-8 (`Fiscalite/loi_avantages_fiscaux_2017_fr.pdf`, en réalité arabe) contient « بنسبة 45 % » près de l'art. 2 mais l'article 23 n'a pas été isolé : **non vérifié**. La NC n° 24/2017 sur cette loi ne cite aucun taux de 45 % (recherche textuelle).
  5. **Exercice de rattachement du 1er avril 2017** : aucune NC de 2017 lue ne le dit ; la note sur la LF 2017 (n° 6) garde 60 % ; le premier texte à écrire 45 % est la NC n° 2/2018 (LF 2018). **Indécidable** sur ce qui a été lu ; hypothèse non attestée : application aux revenus de 2017 (déclaration 2018). À ne pas écrire comme fait.
  6. **Véhicule du 2007** : la LF 2008 (loi n° 2007-70, art. 41) concerne l'art. 12 bis **du code** (amortissements), sans rapport avec le minimum d'impôt.
- **Statut** : 1996 et 1997 vérifiés (texte au JORT) ; pages à confirmer ; 2017 non vérifié.
- **Proposition (à placer dans la section du plafonnement)** : « Le plafonnement a été posé par l'article 23 de la loi de finances pour 1997, qui soumet les personnes physiques bénéficiaires d'exonérations à un impôt minimum égal à 45 % de l'impôt dû sur le revenu global compte non tenu des exonérations [@loi96-113-lf1997, art. 23] ; l'article 62 de la loi de finances pour 1998 l'a relevé à 60 % à partir du 1er janvier 1999 (20 % pour les sociétés) [@loi97-88-lf1998, art. 62]. Il est redescendu à 45 % en 2017 [@loi-avantages-fiscaux-2017] et s'y trouve toujours en 2025 [@dgi-nc-3-2025]. » (Clés à créer. Préciser la phrase sur 2017 tant que l'art. 23 de la loi n° 2017-8 n'est pas relu.)
- **Pour L. 810 (i), art. 16 LF 2019** : non instruit ; l'édition française du JORT n° 104/2018 n'est pas disponible (cf. TODO). Piste : lire le fascicule arabe à l'image.

### Lot 2 (24/12/2026)
- **L. 810 (i), art. 16 LF 2019** : non instruit (budget). L'édition arabe du JORT n° 104/2018 est à lire à l'image.

## L. 718 — « Contribution au budget de l'État » (barème en jours de salaire) dès 2014
- **Réponse** : probable identification avec la **contribution conjoncturelle exceptionnelle de 2014**, instituée par l'art. 28 de la loi de finances complémentaire pour 2014 (loi n° 2014-54 du 19 août 2014) et dont l'art. 29 fixe les taux (NC n° 19/2014 : « articles 28 à 31 de la loi n° 2014-54 du 19 août 2014 » ; pour les salariés et pensionnés, un barème distinct, non lu). **Au titre de la seule année 2014** (déjà établi par le chapitre, § encadré « Deux articles de la même loi »). Un paramétrage à partir de 2014 « sans référence » ne correspond donc pas à un dispositif permanent. Détails du barème « en jours de salaire » **non lus** dans la NC n° 19/2014 (non instruit).
- **Référence** : LFC 2014 = loi n° 2014-54 du 19 août 2014, art. 28-29 ; NC DGI n° 19/2014.
- **Statut** : identification vraisemblable, non vérifiée sur le barème en jours.
- **Proposition** : supprimer le TODO en renvoyant à l'encadré existant ; consigner au backlog modèle que le paramètre « à partir de 2014 » est à borner à 2014 si c'est bien cette contribution.

## L. 941 — Annexes III : « chaque équipe » (cafetiers), catégories de cafés et de coiffeurs
- **Réponse** : non instruit (budget). Pistes : décret d'application du code de 1990 (non identifié), note commune de 1990-1991 (non dans le corpus Notes_Communes ?), Code 1990 `markdown_output/Code_de_lIRPP_et_IS_1990.md` annexe III.
- **Statut** : non instruit. **Proposition** : aucune.

### Lot 2 (24/12/2026)
- **Constat** : `markdown_output/Code_de_lIRPP_et_IS_1990.md` ne reproduit pas les annexes III. On y trouve le mot « équipes » une seule fois, à l'article sur l'amortissement (coefficient 1,5 pour le matériel « fonctionnant à deux équipes », 2 à trois équipes ; lignes 303-304 du fichier). Ce sens (équipe = poste de travail) est un indice, **pas une preuve**, pour « chaque équipe » des cafetiers. Le décret d'application et la doctrine de 1990 n'ont pas été cherchés.
- **Statut** : indécidable avec les sources lues. **Proposition** : conserver le TODO ; ajouter éventuellement « (le code emploie ailleurs “équipe” au sens de poste de travail, art. sur l'amortissement) » seulement après lecture des annexes au JORT de 1989.

## L. 1144 — Produit de l'impôt forfaitaire après 2013
- **Réponse** : non instruit (budget). Les fichiers indiqués par le TODO (`tunisia-data/data/raw/minfinances/reforme_fiscale_2013_2014/`) sont à relire à l'image.
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (budget). Les fichiers de `tunisia-data/data/raw/minfinances/reforme_fiscale_2013_2014/` restent à relire à l'image. **Proposition** : conserver les TODO 1135/1138/1144.

## L. 1175 — Auto-entrepreneur
- (a) Décret-loi n° 2020-33 du 10 juin 2020 « relatif au régime du *mubādir dhātī* (auto-entrepreneur) » : **JORT n° 54 du 10 juin 2020, pp. 1417-1420**, vérifié au catalogue (titre arabe : مرسوم من رئيس الحكومة عدد 33 لسنة 2020 المتعلق بنظام المبادر الذاتي). Les décrets gouvernementaux d'application (liste des activités, art. 2 ; plateforme, art. 3) ne sont **pas retrouvés** par recherche au catalogue (titres arabes ; essais : « المبادر الذاتي », « auto-entrepreneur », « initiative personnelle ») ; **indécidable** dans le budget. Attention : le catalogue renvoie aussi un « décret gouvernemental n° 2020-33 du 17 janvier 2020 » (JORT n° 6, pp. 305-306), **sans rapport** — homonymie à ne pas confondre.
- (b) Liste des services de la créativité digitale (LF 2025, art. 67 § 2) : non retrouvée (recherche « creativite digitale » vide).
- (c) JORT n° 54/2020 : édition française non publiée ; texte lu dans l'édition arabe — l'état est cohérent avec le catalogue.
- (d) Chiffres d'adhésion : non instruit.
- **Statut** : (a) texte fondateur vérifié, décrets d'application indécidables ; (b) (d) non instruits.
- **Proposition** : conserver la citation du décret-loi avec « JORT n° 54 du 10 juin 2020, pp. 1417-1420, édition arabe ».

### Lot 2 (24/12/2026)
- **(a) et (b) : recherche en texte intégral.** Dans `jort_texte.db`, tous les fascicules 2020-2026 sont extraits (statut `ok` : 130 à 159 fascicules par an et par langue). On y a cherché « المبادر الذاتي », « المبادرين الذاتيين », « auto-entrepreneur », « الإبداع الرقمي » et « créativité digitale/numérique ». Les seuls textes trouvés sont les suivants :
  - JORT n° 54/2020 : le décret-loi n° 2020-33 lui-même ;
  - JORT n° 141/2022 : LF 2023 (décret-loi n° 2022-79), art. 52 à 54, pp. 4071-4073. Le catalogue les décrit comme des modifications du régime de l'auto-entrepreneur ; elles n'ont pas été lues ;
  - JORT n° 149/2024 : LF 2025, art. 67, p. 6448.

  **Aucun décret d'application n'a été trouvé** : ni la liste des activités (art. 2), ni la plateforme (art. 3), ni la liste des services de la créativité digitale (LF 2025, art. 67 § 2). Ce résultat ne prouve pas l'absence de décret : l'extraction du texte arabe est parfois défectueuse (cf. JORT n° 104/2018).
- **Statut** : partiel. Le texte fondateur et ses modificatifs sont identifiés. Les décrets d'application sont introuvables au JORT 2020-2026, et leur absence n'est pas établie.
- **Texte proposé** (remplace les points a et b du TODO) : « Les décrets prévus aux articles 2 et 3 du décret-loi n° 2020-33, et celui que prévoit l'article 67 § 2 de la loi de finances pour 2025, n'ont pas été retrouvés au Journal officiel (recherche en texte intégral des fascicules 2020-2026). » Point (d), les chiffres d'adhésion : non instruit.

## L. 1207 — Intérêts courus avant le 10 juin 2020 et payés après (décret-loi n° 2020-30)
- **Réponse** : non résolu. Recherche de « 2020-30 » au catalogue : le décret-loi n° 2020-30 n'est pas retrouvé sous ce numéro (autres textes de 2020 renvoyés, sans rapport) ; aucune NC propre au corpus (déjà constaté par le TODO). **Indécidable** : pas de règle de droit transitoire lue.
- **Statut** : indécidable. **Proposition** : conserver le TODO ; ne pas écrire de règle.

### Lot 2 (24/12/2026)
- **Texte** : décret-loi n° 2020-30 du 10 juin 2020, JORT n° 54 du 10 juin 2020. Le catalogue (`jort_cache.db`, recid 144371) lui donne les pp. **1407-1413**. Le chapitre cite pourtant l'art. 17 en p. 1414 : **page à contrôler à l'image**. D'après le chapitre (art. 17), le texte entre en vigueur dès sa publication. Aucune disposition transitoire sur les intérêts courus n'a été lue.
- **Doctrine** : aucune note commune sur l'art. 12 dans le corpus local (une seule NC de 2020 hors barèmes). Recherche web sur jibaya.tn sans résultat probant.
- **Indices de rang 3, non opposables** : selon Tustex (« un nouveau décret-loi modifie la fiscalité des intérêts sur les dépôts à terme »), la retenue s'opère « au moment du paiement des intérêts ». Selon Espace Manager (« Présentation, analyse et commentaires des dispositions de l'article 12… »), les dépôts conclus auparavant sont « rétroactivement concernés ».
- **Lecture probable, non attestée** : la retenue à la source naît au paiement. Les intérêts payés à partir du 10 juin 2020 seraient donc soumis à 35 %, y compris pour la part courue avant cette date. Aucune note commune ne le confirme.
- **Statut** : partiel (aucune règle transitoire lue ; la lecture repose sur le principe de la retenue au paiement et sur la presse spécialisée).
- **Texte proposé** : « Le décret-loi ne comporte pas de disposition transitoire et entre en vigueur dès sa publication (art. 17) ; la retenue s'opérant lors du paiement, les intérêts payés à partir du 10 juin 2020 y sont soumis, même pour la part courue auparavant — lecture retenue par la presse spécialisée, qu'aucune note commune de la DGI consultée ne confirme. »

## L. 1222 — Revenus de placement 1969-1987 et contexte de 1989-1990
- **Réponse** : non instruit (budget). Pistes : LF 1983 art. 24 (loi n° 82-91), LF 1984 art. 24, loi n° 87-48 ; fascicules JORT 1982-1987 sans couche texte (OCR).
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (budget). L'OCR est faisable (cf. L. 1442) : LF 1983 (loi n° 82-91), art. 24 ; LF 1984, art. 24 ; loi n° 87-48. **Proposition** : conserver le TODO.

## L. 1254 / 1273 / 1285 — Pages imprimées des rapports annuels BCT 1992, 2000 ; contexte 2004
- **Réponse** : non instruit (budget). Fichiers `RA_fr_1992.pdf` (pp. 135 et 137 du fichier) : la page imprimée se lit sur le fichier, non fait. Rapport annuel 2004 de la BCT non récupéré (adresse au catalogue `sources/bct-archives-urls.csv`).
- **Statut** : non instruit. Tâche mécanique (consultation de fichiers) à confier au documentaliste.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (budget). Tâche mécanique, toujours à confier au documentaliste. **Proposition** : conserver les TODO.

## L. 1277 — Année de revenus de la première déduction (loi n° 99-92, comptes épargne en actions)
- **Réponse** : non instruit. Le fascicule LF 1999 (loi n° 98-111) et la loi n° 99-92 sont au corpus (`PDFs/JORT/1999/fr/…`) ; extraction non tentée.
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Texte lu** : loi n° 99-92 du 17 août 1999 relative à la relance du marché financier, **art. 4**, JORT n° 67 du 20 août 1999, **p. 1462**. Lecture par `pdftotext` ; la police est chiffrée par un décalage de 29 caractères, décodé. L'art. 4 ajoute à l'art. 39 un § VIII : sont déductibles les sommes déposées en « comptes épargne en actions », « dans la limite de 50 % du montant déposé au cours de l'exercice concerné par la réduction », plafonnées à **5 000 dinars par an**. Conditions : comptabilité pour les commerçants et les professions non commerciales, certificat de dépôt, non-retrait pendant 5 ans à compter du 1er janvier de l'année qui suit le dépôt. Les conditions d'ouverture et de gestion des comptes sont « fixées par décret ».
- **La loi n'a pas de clause d'application** (art. 1 à 7 lus ; l'avis de note n'indique que l'adoption du 29 juillet 1999). Le décret prévu est le **décret n° 99-2773 du 13 décembre 1999**, JORT n° 102 du 21 décembre 1999, pp. 2667-2668 (catalogue).
- **Conséquence** : en droit, la déduction vaut pour les dépôts de l'année. Mais aucun compte ne pouvait être ouvert avant le décret, publié le 21 décembre 1999. En 1999, seuls les dépôts des tout derniers jours de décembre étaient donc possibles ; en pratique, la première année pleine est 2000. La NC n° 25/2000, qui commente la loi n° 99-92 (citée par la NC n° 14/2002, l. 15), trancherait la question ; elle est **absente du corpus local**.
- **Statut** : partiel (texte et décret lus ; doctrine non lue).
- **Texte proposé** : « La déduction porte sur les sommes déposées au cours de l'année [@loi-99-92-relance-marche-financier, art. 4, p. 1462] ; les comptes n'ont toutefois pu être ouverts qu'après le décret du 13 décembre 1999 qui en fixe les conditions [@decret99-2773-cea], publié le 21 décembre : les revenus de 1999 n'ont pu en bénéficier que pour des dépôts des derniers jours de l'année, et l'année 2000 est la première année pleine. »

## L. 1315 — Modalités de la déduction/restitution sous 10 000 D (dividendes, 2014)
- **Réponse** : la NC n° 3/2015 (« loi n° 2014-59 du 26 décembre 2014 portant loi de finances pour 2015 », fichier `Note_Commune_numéro 3 … 2014-59 …`) énonce : retenue à la source de 10 % sur les bénéfices distribués ; pour les personnes physiques résidentes et non résidentes, « la retenue à la source susvisée est déductible de l'impôt sur le revenu annuel ou est restituable, et ce, si leurs revenus distribués ne dépassent pas **10 000 dinars annuellement** » — seuil **annuel**. L'option, la déclaration et la procédure ne sont pas décrites (confirme le TODO). La même note cite, pour les paradis fiscaux, la liste « annexée au décret n° 2014-3833 du 3 octobre 2014 » (25 %).
- **Statut** : vérifié (seuil annuel) ; procédure indécidable.
- **Proposition** : « Le seuil de 10 000 dinars s'apprécie par an sur les revenus distribués [@dgi-nc-3-2015] ; les textes lus ne décrivent pas la procédure d'option (déclaration, délai). »

## L. 1343 — Contexte 2020-2021 (exposés des motifs, BCT)
- **Réponse** : non instruit. **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (question de contexte, hors priorité). **Proposition** : conserver le TODO.

## L. 1421 — Population couverte (nombre de bénéficiaires)
- **Réponse** : non instruit (statistiques DGI, CMF, FTUSA, BCT). **Statut** : non instruit ; probablement à classer « donnée non publiée » si rien n'est trouvé.

### Lot 2 (24/12/2026)
- **Statut** : non instruit (hors priorité). **Proposition** : conserver le TODO.

## L. 1442 — Année de revenus du premier plafond de 1 500 D (LF 1992, art. 30)
- **Réponse** : indécidable en l'état. Le fascicule `PDFs/JORT/1991/fr/Jo09091.pdf` (loi n° 91-98 du 31 décembre 1991, JORT n° 90) est sans couche texte (extraction vide) ; OCR non fait. Sans article final de date d'application, la règle générale (loi exécutoire le 2 janvier 1992) laisse ouvert 1991/1992 ; la lecture du code consolidé 1990 ne tranche pas. À instruire par OCR de l'art. 30 et recherche d'une note commune de 1992.
- **Statut** : indécidable (OCR requis).

### Lot 2 (24/12/2026)
- **Texte lu (OCR)** : LF 1992 (loi n° 91-98 du 31 décembre 1991), **art. 30**, JORT n° 90 du 31 décembre 1991, **p. 2084** (page 4 du fichier `PDFs/JORT/1991/fr/Jo09091.pdf` ; OCR `tesseract -l fra` à 300 dpi, lisible). L'article remplace le § 7 de l'art. 38 (intérêts de l'épargne-logement) et le § I de l'art. 39 du code. Sont désormais déductibles « les intérêts perçus par le contribuable **au cours de l'année** » :
  - au titre des comptes spéciaux d'épargne (banques, CENT, Caisse d'épargne nationale de Tunisie) ;
  - ou au titre des emprunts obligataires « **émis à partir du 1er janvier 1992** » ;
  - dans la limite d'un montant annuel de **1 500 dinars**, dont **au plus 1 000 dinars** pour les intérêts des comptes spéciaux d'épargne. Ce sous-plafond n'est pas mentionné dans le chapitre.
- **Clause d'application** : aucune. Les pages 2082-2091 (texte de la loi) ont été passées à l'OCR. On y a cherché « à partir du », « revenus réalisés », « au titre de l'année » et « application » : la seule date d'effet trouvée est celle de l'émission des obligations.
- **Deux lectures** :
  1. Revenus de 1991, déclarés en 1992 sous la loi alors exécutoire.
  2. Revenus de 1992. Cette lecture est plus cohérente avec le texte : intérêts « perçus au cours de l'année », obligations émises à partir du 1er janvier 1992. Elle suit aussi la convention du chapitre, qui rattache une LF de l'année N aux revenus de N.

  Aucune note commune de 1992 n'est au corpus (le corpus Notes_Communes commence vers 2000).
- **Statut** : partiel. Texte lu. La lecture « revenus 1992 » est probable, non attestée par la doctrine.
- **Texte proposé** : « La loi de finances pour 1992 plafonne la déduction des intérêts perçus au cours de l'année à 1 500 dinars, dont 1 000 dinars au plus pour les comptes spéciaux d'épargne, les obligations n'étant concernées que si elles sont émises à partir du 1er janvier 1992 [@loi91-98-lf1992, art. 30, p. 2084] ; faute d'article de date d'application, le plafond est rattaché ici aux revenus de 1992, ce qu'aucune note commune retrouvée ne confirme. »

## L. 1538 — Année de revenus du plafond de 50 000 D (décret-loi n° 2011-28, art. 4)
- **Réponse** : non instruit en profondeur. Le texte consolidé 2019 de l'art. 39 bis (code) porte « dans la limite de 50 000 dinars par an » (comptes épargne pour l'investissement) ; le TODO vise le plafond du compte épargne en actions. Aucune NC de 2011 n'a été lue.
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Texte lu** : décret-loi n° 2011-28 du 18 avril 2011, **art. 4**, JORT n° 27 du 19 avril 2011, **p. 487** (`pdftotext`, édition française). L'article relève à 50 000 dinars le montant de « 20.000 dinars » prévu au § VIII de l'art. 39 (comptes épargne en actions). L'édition française imprime « 50.0000 dinars » : **coquille**, à vérifier sur l'édition arabe.
- **Clause d'application** : aucune pour l'art. 4. Seuls portent une date l'art. 1 (montants libérés jusqu'au 31/12/2012), les art. 9 et 13, et l'art. 15 (art. 5 et 6 jusqu'au 31/12/2011). L'art. 16 renvoie à la publication au JORT.
- **Doctrine** : aucune note commune sur le décret-loi n° 2011-28 au corpus (recherche de « 2011-28 » dans Notes_Communes : rien) ; pas d'aide-mémoire 2011 au corpus. Le précédent de la NC n° 16/2004 (`dgi-nc-16-2004` : revenus 2003 pour le plafond de 20 000 D) ne transpose pas : il repose sur une clause expresse (LF 2004, art. 105). Le code consolidé 2019 de la DGI porte « dans la limite de 50.000 dinars par an (Modifié … Art 4 du décret-loi n° 2011-28 du 18/04/2011 …) ».
- **Deux lectures** :
  1. Dépôts de toute l'année 2011, c'est-à-dire les revenus 2011 déclarés en 2012. Le plafond est annuel et s'apprécie à la clôture de l'année.
  2. Seuls les dépôts postérieurs à l'entrée en vigueur (25 avril 2011).

  Aucun texte lu ne tranche.
- **Statut** : partiel. Texte lu. Année de rattachement indécidable ; la lecture (1), revenus 2011, est probable.
- **Texte proposé** : « Le décret-loi n° 2011-28 porte le plafond à 50 000 dinars par an [@decret-loi-2011-28, art. 4, p. 487] sans fixer de date d'application ; le plafond étant annuel, il est rattaché ici aux revenus de 2011, ce qu'aucune note commune retrouvée ne précise. »

## L. 1591 — Extension 2002 aux FCP en valeurs mobilières (LF 2002, art. 21 à 28)
- **Réponse** : relève du modèle/tableau engendré (ajout d'une ligne), non de la recherche ; la source (loi n° 2001-123, JORT n° 104 du 28 décembre 2001) est au corpus (`PDFs/JORT/2001/fr/Jo1042001.pdf`, texte extractible). Pas de recherche additionnelle utile.
- **Statut** : à traiter côté modèle ; référence vérifiée au catalogue.

### Lot 2 (24/12/2026)
- **Texte lu** : LF 2002 (loi n° 2001-123), **art. 21**, JORT n° 104 du 28 décembre 2001, **p. 4252**. L'article ajoute à l'art. 52-II-2 « les revenus de capitaux mobiliers réalisés par le fonds commun de placement en valeurs mobilières prévu par la loi n° 2001-83 » : retenue à la source **définitive**, « le reste sans changement ». Les art. 22 à 28 (pp. 4252-4253) traitent les revenus des parts comme des revenus distribués et règlent le régime des fonds communs de créances. La **NC n° 45/2002** (`dgi-nc-45-2002`) précise que cette retenue est « définitive et libératoire au taux de 20 % » (art. 21).
- **Régime antérieur** : loi n° 92-107 du 16 novembre 1992, **art. 21 B**, JORT n° 78 du 20 novembre 1992, p. 1513 (OCR). Les sommes attribuées par le fonds ne supportaient aucun impôt. Les revenus de capitaux mobiliers du fonds étaient imposés au nom des copropriétaires, avec imputation de la retenue, et le gérant pouvait opter pour une retenue libératoire de 20 %. Ce régime a été abrogé par la loi n° 2001-83, art. 2 (NC n° 45/2002).
- **Statut** : résolu (référence et contenu). La date d'effet n'est pas lue : pas d'article d'application relevé dans la LF 2002 pour l'art. 21, et la NC n° 45/2002 n'en donne pas. Retenir provisoirement l'exécution de la LF.
- **Ligne proposée pour le tableau `irpp_epargne_fonds`** : « 2002 (LF ; date d'effet non relue) | loi n° 2001-123, LF 2002 [@loi2001-123-lf2002, art. 21, p. 4252 ; @dgi-nc-45-2002] | 52-II-2 étendu aux revenus de capitaux mobiliers des fonds communs de placement en valeurs mobilières : retenue définitive et libératoire de 20 % (auparavant : imposition au nom des copropriétaires ou option du gérant pour 20 % libératoire, loi n° 92-107, art. 21 B) | extension ». Le versement dans l'arbre des paramètres reste à faire côté modèle.

## L. 1593 — Régime antérieur des SICAV ; date d'effet de la loi n° 2005-59
- **Réponse** : non instruit. La loi n° 2001-83 abroge le titre II de la loi n° 88-92 et le titre premier de la loi n° 92-107 (déjà lu par le chapitre) ; ces deux lois sont au catalogue mais non lues ici. La date du 26 juillet 2005 pour la loi n° 2005-59 reste à confirmer sur l'édition arabe du JORT n° 57 (« 21 juillet 2005 » contre « 21 juillet 2004 » en français : la loi étant du 18 juillet 2005, la date « 2004 » de l'édition française est une coquille évidente — argument tiré de la date de la loi elle-même, à ne retenir qu'après contrôle à l'image).
- **Statut** : partiel (argument de cohérence), non vérifié.

### Lot 2 (24/12/2026)
- **Régime antérieur des SICAV : résolu.** La NC n° 45/2002 (`dgi-nc-45-2002`) décrit le « régime en vigueur au 31 décembre 2001 » :
  - les SICAV sont exonérées de l'IS (art. 46 du code) ;
  - leurs revenus de capitaux mobiliers supportent une retenue libératoire de 20 % (art. 52) ;
  - la LF 2002 n'y apporte « aucune modification ».

  La LF 2002, **art. 94** (JORT n° 104/2001, **p. 4260**), remplace dans l'art. 46 § 9 le renvoi « sociétés d'investissement à capital variable prévues par la loi n° 88-92 du 2 août 1988 » par un renvoi à la loi n° 2001-83.
- **Origine (OCR)** : loi n° 88-92 du 2 août 1988, **titre III « Les avantages fiscaux et financiers », art. 21**, JORT n° 52 du 2 août 1988, p. 1105. Les « sociétés d'investissement » sont exonérées notamment :
  - des droits sur les actes de constitution et de variation du capital ;
  - de l'impôt sur les bénéfices des sociétés ;
  - de l'impôt sur les revenus des valeurs mobilières qu'elles détiennent et de celui dû sur les bénéfices qu'elles distribuent ;
  - de la taxe sur les établissements, de la contribution de solidarité, de la TFP et de la contribution au FOPROLOS.

  L'art. 22 accorde un dégrèvement pour les souscriptions.
- **Correction de prémisse** : le titre II de la loi n° 88-92, que la loi n° 2001-83 (art. 2) abroge, est « Les sociétés d'investissement à capital variable » (art. 10 à 20 : organisation). Ce n'est pas le titre fiscal. Le titre III n'est pas visé par l'abrogation rapportée dans le TODO. Sa portée pour les SICAV après 2001 n'est pas établie par un texte lu.
- **Loi n° 2005-59** : la mention de dépôt de l'édition arabe (dernière page de `Ja0572005.pdf`, OCR `-l ara`) porte « 21 juillet 2005 ». L'édition française (`jort_texte.db`) imprime « 21 juillet 2004 » : coquille confirmée. La date d'effet du 26 juillet 2005 est cohérente avec la règle d'exécution cinq jours après le dépôt (règle non relue ici).
- **Statut** : résolu.
- **Texte proposé** (remplace le TODO) : « Jusqu'en 2001, les SICAV sont exonérées de l'impôt sur les sociétés (article 46 § 9 du code, qui renvoyait à la loi n° 88-92) et leurs revenus de capitaux mobiliers supportent une retenue libératoire de 20 % ; la loi de finances pour 2002 n'y change rien et se borne à mettre le renvoi à jour (art. 94) [@dgi-nc-45-2002 ; @loi2001-123-lf2002, art. 94, p. 4260]. L'exonération remonte à l'article 21 de la loi n° 88-92 (titre III), que la loi n° 2001-83 n'abroge pas. » Clé à créer : loi n° 88-92 (et loi n° 92-107 pour L. 1591).

## L. 1635 — Liste des États à régime fiscal privilégié
- **Réponse (chaîne de textes, catalogue JORT)** :
  1. **Décret n° 2014-3833 du 3 octobre 2014** « fixant la liste des paradis fiscaux concernés par l'article 44 de la loi n° 2013-54 du 30 décembre 2013 » : JORT n° 86 du 24 octobre 2014 (pages non indiquées au catalogue) ; liste reproduite en annexe n° 3 de la NC n° 3/2015.
  2. **Arrêté du ministre des Finances du 25 mars 2019** fixant la liste des pays et territoires à régime fiscal préférentiel (art. 35 de la loi n° 2018-56 du 27 décembre 2018) : JORT n° 27 du 2 avril 2019 (pages non indiquées).
  3. **Arrêté du 26 septembre 2022** (modificatif) : JORT n° 108 du 30 septembre 2022, pp. 2723-2727.
  4. **Arrêté du 5 juin 2026** (modificatif) : JORT n° 57 du 5 juin 2026, p. 1059.
  Un arrêté distinct du 15 juin 2022 (JORT n° 69, pp. 1932-1934) fixe une liste d'États ayant conclu un accord d'échange de renseignements : **ne pas confondre**. Le contenu des listes n'a pas été extrait.
- **Statut** : vérifié au catalogue (existence, dates, JORT) ; contenu des listes et pages 2014/2019 non lus.
- **Proposition** : « La liste est fixée par le décret n° 2014-3833 du 3 octobre 2014 (JORT n° 86 du 24 octobre 2014), puis, depuis 2019, par arrêté du ministre des Finances du 25 mars 2019 (JORT n° 27 du 2 avril 2019), modifié le 26 septembre 2022 (JORT n° 108, p. 2723) et le 5 juin 2026 (JORT n° 57, p. 1059). » Faire contrôler l'intitulé exact (« paradis fiscaux » 2014 / « régime fiscal préférentiel » 2019) à l'image.

## L. 1727 — CSS : LF 2025 et état du droit à partir de 2026
- **Réponse** : non instruit (budget). Piste : NC DGI sur la LF 2025 et la LF 2026 (arts relatifs à la contribution sociale de solidarité) ; texte arabe de la loi n° 2025-17 à lire à l'image.
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **LF 2025 (loi n° 2024-48)** : recherche en texte intégral du JORT n° 149/2024 (édition française). La « contribution sociale de solidarité » n'y figure qu'à l'art. 37 §§ 10-11 (IS, taux de 40 % ou 35 %, pp. du fichier 13-14). **Aucune disposition sur la CSS des personnes physiques**, et la NC n° 3/2025 n'en parle pas. Le « maintien opéré par la LF 2025 » visé par le TODO n'existe donc pas dans le texte lu. Il était inutile : la NC n° 1/2023 confirme que la LF 2023 (art. 22) couvre déjà les revenus dont la déclaration échoit en 2023, 2024 et 2025, et pour les salariés et pensionnés, les sommes payées du 1er janvier 2023 à la fin de 2025.
- **LF 2026 (loi n° 2025-17)**, **art. 87** « مواصلة تطبيق الأحكام الاستثنائية للمساهمة الاجتماعية التضامنية » (poursuite des dispositions exceptionnelles de la CSS), JORT n° 148 du 12 décembre 2025, **pp. 4253-4254**, édition arabe seule (lue sur la couche texte de `jort_texte.db`).
  - Le § 1 porte sur l'IS : bénéfices dont la déclaration échoit de 2023 à 2026.
  - Le § 2 modifie l'alinéa 3 du § 7 de l'art. 53 de la LF 2018. Le régime d'exception (demi-point et dispense) s'applique aux revenus « dont la déclaration échoit au cours des années **2023 à 2026** », par dérogation au premier tiret du § 2 de l'art. 53.
- **État du droit** :
  - Revenus 2025, déclarés en 2026 : demi-point.
  - Revenus 2026, déclarés en 2027 : retour à la majoration d'un point (art. 53 § 2), sauf nouveau texte.
  - Non établi : le sort des retenues sur les salaires et pensions **payés en 2026**. L'art. 87 ne vise que l'échéance de déclaration, et aucune note commune de 2026 ne le commente au corpus.
- **Statut** : résolu (texte lu) ; page à confirmer à l'image ; retenues 2026 sur salaires non établies.
- **Texte proposé** : « La loi de finances pour 2025 ne modifie pas la contribution des personnes physiques ; celle pour 2026 prolonge le demi-point et la dispense aux revenus dont la déclaration échoit en 2026 [@lf-2026, art. 87, pp. 4253-4254, édition arabe]. Pour les revenus de 2026, déclarés en 2027, la majoration d'un point s'applique de nouveau, sauf texte nouveau. »

## L. 1806 — Tableau des réformes : textes absents
- **Réponse** : une partie est résolue par le bloc « art. 12 bis » ci-dessus (origine du taux de 60 % : loi n° 97-88, art. 62, effet 1er janvier 1999 ; **le taux initial de 45 % : loi n° 96-113, art. 23**). Les autres lignes (art. 61 et 76 LF 1998 ; art. 71 LF 2002 ; art. 42 LF 2011 ; travailleuses agricoles) : non instruites ; le PDF de la LF 1998 (`PDFs/JORT/1997/fr/Jo10497.pdf`) est extractible et permet de lire les art. 61 et 76 (page 2440 environ pour l'art. 62, donc les art. 61 et 76 voisins).
- **Statut** : partiel.

## L. 1893 — Clés bibliographiques provisoires (bibliographe)
- **Réponse** : relève du bibliographe (Zotero). Clés proposées par la présente note : `loi96-113-lf1997` (loi n° 96-113 du 30 décembre 1996, JORT n° 105 du 31 décembre 1996), `loi97-88-lf1998` (loi n° 97-88 du 29 décembre 1997, JORT n° 104 du 30 décembre 1997), `dgi-nc-3-2025`, `dgi-nc-3-2015`, `dgi-nc-2-2018`. Leur existence au fonds commun n'a pas été contrôlée.
- **Statut** : non instruit.

### Lot 2 (24/12/2026)
- **Contrôle d'existence** : le livre « fiscalité » déclare comme bibliographies `references.json`, `../references.json` et `../references.bib` (`site/fr/fiscalite/_quarto.yml`, l. 40). Toutes les clés citées hors commentaires dans `_impot_revenu.qmd` se résolvent dans `site/fr/fiscalite/references.json` ∪ `site/fr/references.json` (0 clé manquante ; contrôle par script). Les vingt clés « provisoires » existent donc ; leur présence dans Zotero (groupe 6529669) n'a pas été contrôlée. `docs/notes/biblio-a-rapatrier.md`, cité par le TODO, **est absent du worktree**.
- **Clés du lot 1 à ne pas créer** : `loi96-113-lf1997` et `loi97-88-lf1998` font double emploi avec `lf-1997` (loi n° 96-113) et `lf-1998` (loi n° 97-88), qui existent déjà.
- **Clés existantes pour le lot 2** : `loi91-98-lf1992`, `loi-99-92-relance-marche-financier`, `decret99-2773-cea`, `decret-loi-2011-28`, `loi2001-123-lf2002`, `dgi-nc-45-2002`, `loi2005-59-fonds-amorcage`, `decret-loi-2020-30`, `decretloi2020-33`, `lf-2023`, `lf-2025`, `lf-2026`, `dgi-nc-16-2004`.
- **Clés à créer** : loi n° 88-92 du 2 août 1988 (sociétés d'investissement) ; loi n° 92-107 du 16 novembre 1992 ; NC n° 1/2023.
- **Statut** : résolu (existence) ; Zotero non contrôlé.

---

## Reports et lacunes du lot 2 (24/12/2026)
**Reports** :
- non repris dans le lot 2 : 154, 453, 1144, 1222, 1254/1273/1285, 1343, 1421, 810 (i) ;
- NC n° 25/2000 (loi n° 99-92), à chercher sur jibaya.tn ;
- édition arabe du décret-loi n° 2011-28 (coquille « 50.0000 ») ;
- page de l'art. 17 du décret-loi n° 2020-30 (catalogue pp. 1407-1413 ; le chapitre cite p. 1414) ;
- date d'effet de l'art. 21 LF 2002 ;
- art. 52 à 54 LF 2023 (auto-entrepreneur), non lus ;
- retenue CSS sur les salaires payés en 2026 ;
- contrôle à l'image des pp. 4253-4254 du JORT n° 148/2025 ;
- présence des clés dans Zotero.

**Lacunes** :
- notes communes antérieures à 2000 absentes du corpus (1992, 1999-2000) ;
- aucune NC sur le décret-loi n° 2011-28, ni sur l'art. 12 du décret-loi n° 2020-30, ni sur l'art. 87 LF 2026 ;
- aide-mémoire fiscal 2011 absent ;
- annexes III du code de 1990 absentes de `Code_de_lIRPP_et_IS_1990.md` ;
- décrets d'application de l'auto-entrepreneur introuvables ;
- `docs/notes/biblio-a-rapatrier.md` absent du worktree ;
- clés à créer : loi n° 88-92, loi n° 92-107, NC n° 1/2023.

## Reports et lacunes (pour versement au backlog `docs/notes/backlog-irpp.md`)
**Reports** : OCR de LF 1991 (JORT n° 90/1991) pour l'art. 30 (1 500 D) ; lecture à l'image des pages 2579 (loi 96-113) et 2440 (loi 97-88) ; art. 23 de la loi n° 2017-8 et exercice de rattachement ; art. 16 LF 2019 (arabe, JORT n° 104/2018) ; barème « en jours » de la contribution 2014 (NC n° 19/2014) ; décrets d'application auto-entrepreneur ; décret-loi n° 2020-30 ; art. 61 et 76 LF 1998 (PDF extractible) ; rapports BCT 1992, 2000, 2004 ; NC sur LF 2025-2026 relatives à la CSS.
**Lacunes** : édition française du JORT n° 148/2025 (inexistante ; le fichier « fr » est l'arabe) ; notes communes de barèmes agricoles pour les revenus 2004, 2006, 2007 (hors céréales), 2014-2016, 2018, 2022, et NC n° 15/2026 ; origine précise de l'art. 12 bis avant 1996 ; paramètre « 45 % à partir de 2020 » du modèle à corriger (la baisse à 45 % date de 2017) ; URL jibaya.tn des notes (non vérifiées).

## Lot 3 (25/12/2026)

Juriste (lecture seule, OCR page par page), puis contrôle à l'image par la session principale de chaque
page citée : LF 1977 pp. 3165-3166, LF 1983 p. 2881, LF 1984 p. 3374, LF 1988 p. 1630, loi n° 87-48
p. 960, LF 2019 (édition arabe, JORT n° 104/2018) pp. 5441-5442 (couche texte), rapports BCT 1992
(folios 138 et 139) et 2000 (folio 225). Aucune erreur relevée dans le compte rendu du juriste.

- **L. 154 (tarifs CPE)** : résolu en partie. Décret du 30 juin 1956, art. 9, JORT n° 52 des 29-30 juin
  1956, p. 886 (revenus 1955 : 20 lignes, néant jusqu'à 180 000 F, 1 % à 30 % au-dessus de 6 000 000 F ;
  plafond 25 %). Loi n° 58-45, art. 8, JORT n° 25 des 28-31 mars 1958, p. 322 (revenus 1957 : 27 lignes,
  jusqu'à 50 % au-dessus de 8 600 000 F ; plafond 35 % ; deux cellules OCR, 24 % et 30 %, à contrôler à
  l'image). LF 1977 (loi n° 76-115), art. 25, p. 3165 : 25 tranches, 1,15 % à 83,50 % (7 800,001-8 200 D),
  taux du revenu global à la limite (42,90 % à 8 200 D), pas de ligne au-delà ; art. 26, p. 3166 :
  plafond 55 %. Aucune année de revenus lue. Autres LF 1967-1979 lues (73-82 art. 10, 75-83 art. 8,
  77-81 art. 7, 78-59 art. 8, 70-66 art. 7-8) : exemptions et déductions seulement. Décret n° 84-1265
  du 16 octobre 1984 (JORT n° 64 du 2 novembre 1984, pp. 2472-2477) : table de cotes du barème de 1983.
  Intégré : prose fr+ar (§ tarifs successifs, note du tableau des plafonds) ; TODO réduit.
- **L. 1226 (placements 1969-1987)** : partiel. LF 1983 art. 27 et 29, p. 2881 (IRVM crédit d'impôt sur la
  CPE, ≤ 25 % du revenu imposable, ni reportable ni restituable ; taux « fixé » à 25 % sur dividendes,
  tantièmes et jetons) ; l'art. 24 cité par le TODO ne vise que la quote-part de frais (patente). LF 1984
  art. 24, p. 3374 (exonération de l'impôt sur les revenus des créances : dépôts en devises et dinars
  convertibles). Loi n° 87-48, art. 1-3 et 5, p. 960 (avoir fiscal 45 % ; exonération de la contribution
  de solidarité ; 20 % nominatives / 30 % porteur ; option libératoire 30 % ; effet 1/1/1988). Intégré :
  prose fr+ar et trois lignes de registres (`r-epargne-interets-1984`, `r-epargne-distribues-1983`,
  `r-epargne-distribues-1988-titres`) ; clé créée `loi-87-48-titres-participation`.
- **L. 809, point 1 (LF 2019 art. 16)** : résolu. Points 1-2 touchent l'art. 44 § II (suppression de
  « المحلي » au 1er tiret ; ajout « أو نصفها » au 2e tiret) sans taux ; 13,5 % aux seuls art. 49 § II,
  51 bis et 52 ; art. 18 : bénéfices réalisés à partir du 1er janvier 2021. Intégré fr+ar.
- **L. 1143 (produit du forfait après 2013)** : indécidable localement. TODO récrit avec les chiffres
  repérés (fichier et page) ; les diapositives 2009-2011 sont déjà exploitées.
- **L. 1258, 1277 (BCT)** : résolu. RA 1992 : fichier p. 135 = p. 138 imprimée (« distorsions », « a
  aligné ») ; fichier p. 136 = p. 139 (« l'encouragement des autorités monétaires ») ; RA 2000 : fichier
  p. 231 = p. 225. Citations complétées fr+ar ; TODO 1992 retiré, TODO 2000 réduit à la loi n° 99-92.

### Reports et lacunes du lot 3

- Tarifs CPE antérieurs aux revenus de 1955 ; arrêtés de barème du 30 juin 1956 (p. 911) et du 28 avril
  1958 (p. 518) ; cellules 1958 à l'image ; année de revenus du barème de 1977 ; cotes du décret
  n° 84-1265 contre le barème de 1983 ; ajouter 1955, 1957 et 1977 au tableau et à la figure CPE
  (générateur `figures/baremes_revenu`).
- Taux de l'impôt sur les revenus des créances 1969-1982 : aucun modificatif lu hors exonérations.
- Produit du forfait après 2013 : gbo.tn, Bulletin du RNE ; libellés des diapositives 7-8 et année des
  394 976 forfaitaires (2013-06_ar_waqi.pdf).
- Contexte 2004 (rapport BCT 2004) ; exposé des motifs de la loi n° 99-92 ; contexte de la réforme
  1989-1990 propre aux revenus de placement.
- Terminologue (édition arabe), passe du 2026 (terminologie-jetons) : **indécidable** pour les trois
  termes, texte laissé en l'état. Cherché : JORT 2018 n° 104 (LF 2019, AR, couche texte : « امتياز
  جبائي » n'y désigne qu'un avantage fiscal général, p. 5459 sqq. ; ni « منح الحضور » ni
  « منابات الأرباح ») ; JORT 2025 n° 148 (LF 2026, AR) : « امتياز جبائي » = avantage fiscal général
  (art. 33 nouveau, 55), pas l'avoir fiscal ; JORT 1990 n° 1 (loi 89-114, AR, scan sans couche
  texte, OCR partiel pp. 13-17 seulement : art. 27 à 45 hors art. 29-33, non lus) ; code IRPP-IS
  du corpus local : français seul ; LF 1983 AR (JORT 84/1982, scan non océrisé). Indice isolé : le
  JORT 104/2018 intitule un compte « مكافآت الحضور وأقساط الأرباح الراجعة للدولة » (jetons de
  présence = **مكافآت الحضور**, non « منح الحضور ») : pas un texte de l'IRPP, ne tranche pas.
  Constat interne : « محاضر جلسات » n'apparaît qu'une fois (titre de la chronologie,
  `site/ar/fiscalite/_impot_revenu.qmd` l. 1388) ; le corps (l. 1230, 1392) écrit déjà « منح
  الحضور », « منابات الأرباح » et « امتياز جبائي (avoir fiscal) ». Piste : OCR de l'art. 29 à 33
  de la loi 89-114 (JORT 1990 n° 1 ou 1989 n° 88, AR) et du JORT 84/1982 pp. 3070 sqq.
  Aucun fichier de glossaire modifié (aucune entrée de ces notions dans `glossaire.yml`).
  25/12 : titre l. 1388 aligné sur le corps (« منح الحضور »), par cohérence interne seulement ; le
  terme reste à attester au JORT (candidat concurrent : « مكافآت الحضور »).
- **Passe du 25/12 soir (documentaliste, OCR des scans ; fichiers /tmp seulement)** :
  - *Termes arabes* : **vérifié** — loi 89-114, JORT 1990 n° 1, p. 8, art. 30-3 (éd. arabe, OCR) :
    « مكافآت الحضور الممنوحة لأعضاء مجلس الإدارة أو مجلس المراقبة بصفتهم تلك ومكافآت أعضاء مجلس
    الإدارة » = « jetons de présence et tantièmes ». Jetons = **مكافآت الحضور** ; tantièmes =
    **مكافآت أعضاء مجلس الإدارة** (« منابات » n'y désigne que des parts sociales, art. 29-II et 31).
    Corrigé dans `site/ar/fiscalite/_impot_revenu.qmd` (l. 1230, 1388, 1392) et le libellé de
    `irpp_epargne_jetons` (générateur + liens.yml). *Avoir fiscal* : **indécidable** (absent des
    art. 29-35) ; « امتياز جبائي (avoir fiscal) » laissé avec la glose française ; pistes : JORT 84/1982
    (LF 1983, ar) et loi 87-48 (ar).
  - *CPE, arrêté du 30 juin 1956* (JORT n° 52, pp. 911-913) : table de cotisations par tranches de
    20 000 F (et non barème à taux), de 180 001 F (300 F) à 5,6 M F au moins (lecture arrêtée là) ;
    *arrêté du 28 avril 1958* (JORT n° 37 des 9-13 mai 1958, pp. 518-521, art. 8 loi 58-45) : même table,
    prolongée jusqu'à 7,78 M F. OCR bruité : cotes non relues une à une à l'image.
  - *Barème 1977* : loi 76-115, art. 25-26, JORT n° 83 du 31/12/1976, pp. 3165-3166 (26 tranches, plafond
    55 %) ; **année de revenus indécidable** (aucune clause d'application aux pp. lues).
  - *Décret 84-1265* (JORT n° 64 du 2/11/1984, pp. 2472-2477) : **cohérent** avec le barème 1983 (loi
    82-91 art. 9, JORT 84/1982 p. 2877) — cotes par tranches de 20 D, sans taux nouveau (contrôles à
    6 000 D et 25 000 D exacts). Bornes des tranches 1983 < 3 500 D non lues (réocériser p. 2877).
  - Restent : tarifs CPE avant 1955 (JOT 1932-1955), fin de la table de 1956.
- **Passe du 25/12 nuit (documentaliste, OCR ; /tmp seulement)** :
  - *Avoir fiscal* : **vérifié** — « **مكتسب جبائي** » (loi 87-48, art. 1, éd. arabe, JORT n° 56/1987,
    `1987/ar/Ja05687.pdf` p. 4, OCR puis image : « أحدث مكتسب جبائي بنسبة 45٪ من المرابيع الموزعة… »).
    Corrigé dans `site/ar/fiscalite/_impot_revenu.qmd` (l. 1230, 1393). Le même article nomme le crédit
    d'impôt de l'art. 27 de la loi 82-91 « **الاعتماد الجبائي** », alors que le chapitre écrit partout
    « رصيد ضريبي » (l. 83, 1230, 1369, 1392, 1394). **Tranché (décision B, 26/12)** : aligné sur
    « اعتماد جبائي » après OCR des éditions arabes : LF 1983 art. 27-28 (`1982/ar/Ja08482.pdf`, p. 7 du
    fascicule : « إحداث اعتماد جبائي », « لا يؤجل ولا يرجع الاعتماد الجبائي الذي لم يقع طرحه ») ; LF 1988
    art. 29 (`1987/ar/Ja09187.pdf`, p. 6 : « يحدث اعتماد جبائي بنسبة 20 % ») ; LF 1989 art. 60
    (`1988/ar/Ja08788.pdf`, p. 14 : « يعتبر الأداء الذي دفع ... لسنة 1987 اعتمادا جبائيا »). « ائتمان ضريبي »
    (LF 1988, l. 1230) aligné aussi. OCR seul, non relu à l'image (chiffres non en cause).
  - *Bornes du barème 1983 < 3 500 D* (loi 82-91 art. 9, JORT n° 84/1982 p. 2877, OCR 300 dpi contrôlé à
    l'image) : 0-900 : 0 % ; 900,001-1 300 : 5 % (1,53 % à la limite) ; 1 300,001-1 500 : 10 % (2,66 %) ;
    1 500,001-2 000 : 15 % (5,75 %) ; 2 000,001-2 500 : 20 % (8,6 %) ; 2 500,001-3 000 : 25 % (11,33 %) ;
    3 000,001-3 500 : 30 % (14 %, OCR seul). À reporter dans le tableau CPE si le barème 1983 y entre.
  - *Barème 1977* : **indécidable** confirmé — loi 76-115 lue jusqu'à l'art. 84 (p. 3171) : aucune clause
    d'application générale ni propre aux art. 25-26 (clauses voisines : art. 15, 18, 20, 28, au 1er janvier
    1977, pour d'autres objets). Piste : circulaire d'application de 1977.
  - Restent : tarifs CPE avant 1955, fin de la table de 1956.
- Recherche FTS de l'édition arabe : les espaces parasites (« ال رائد ») font échouer les requêtes ;
  chercher par numéros (« الفصل16 », « 13,5 »).
- Non instruits (bas de priorité) : 453, 941, 1292 (contexte 2004), 1343, 1421.

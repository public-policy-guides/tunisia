# Backlog repris du précis — finances-locales-informel

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Repris de `docs/notes/backlog-precis-herite.md` (lignes 5565-6178 : « Citations répétées » et
« Les finances locales » ; lignes 6679-6693 : « Informel »), le 2026-12-05. Vérification par
grep ciblé dans `site/fr/finances_locales/`, `site/fr/informel/`, `site/fr/prestations_sociales/`
(repères) et `precis/fr/...` (précis, `origin/master` + 1 commit local). Aucun des numéros `#NNN`
cités dans ces deux plages (657, 667, 671, 673, 679, 685, 701, 722, 726, 810-821) ne correspond à
une colonne « precis » de `docs/notes/precis-tickets-transferes.tsv` : ce sont des numéros de PR
du précis, pas des tickets transférés ; aucun numéro de ticket repères n'est donc à reporter dans
ce lot.

## Ouvert

### Citations répétées (suggestion non engagée)

- [ ] Décider si l'on adopte la convention « source principale déclarée en tête de section » pour
      réduire les citations répétées (ex. loi n° 97-11 jusqu'à 28 fois/chapitre, Dafflon et
      Gilbert 56 fois), avec un contrôle dans `scripts/verifier.sh` (seuil à fixer). Suggestion
      seule, jamais mise en œuvre. (hérité l. 5565)

### Finances locales — volume entier

- [ ] Chronologie des textes en annexe, question du plan restée ouverte (abandonnée faute
      d'exister) ; chapitre propre aux régions ; taxes affectées à des fonds hors budgets locaux :
      à trancher si le volume est repris. (hérité l. 5663)
- [ ] Édition française du code des collectivités locales de 2018 et du décret-loi n° 2026-4 à
      obtenir (traductions actuelles de travail, sans guillemets) ; numéro spécial du JORT du
      10 février 2014 (Constitution) à obtenir. (hérité l. 5614, 5619, 5650)
- [ ] Décret-loi n° 2026-4 : art. 13 (domaines de compétence) à rapprocher du code de 2018 et
      textes d'application non recherchés ; à l'entrée en vigueur du texte, tout ce que le volume
      dit des conseils élus et du budget communal sera à récrire. (hérité l. 5618, 5654-5658)
- [ ] 2012 : décrets de dissolution, nomination et prorogation à lire ; rien n'établi sur ce qui
      relie les prorogations aux élections de 2018. (hérité l. 5620-5621)
- [ ] Définitions des ratios publiés par la Direction générale des collectivités locales
      (autonomie, rémunération, recouvrement, 2008-2019) non publiées avec les séries ; fiche
      `r-fl-dgct-definitions-ratios` non tranchée. (hérité l. 5658-5661 ; confirmé toujours TODO
      dans `site/fr/finances_locales/_budgets.qmd` l. 522)
- [ ] Classe `.insecable` : limitée aux tableaux, une date ou un nombre à espace peut encore se
      couper en fin de ligne dans le texte courant du volume — à trancher. (hérité l. 5661-5663)
- [ ] Glossaire des notions (volume entier) : 40 notions `provisoire` (termes arabes sans texte
      bilingue) ; termes restants « الرسم » (taxe) et « معلوم الاستعمال » (redevance
      d'utilisation) ; 4 entrées à créer par le terminologue (subvention annuelle du budget de
      l'État, subvention d'équilibre, fonds d'appui à la décentralisation, fonds de coopération
      des collectivités locales) — absentes de `site/fr/finances_locales/_glossaire.qmd`.
      (hérité l. 5633-5637)
- [ ] Références à lire : Dafflon et Gilbert PARD 2021 (transferts) et 2022, Hammami/Dafflon/
      Gilbert PARD 2021 (compétences), Dafflon RTF n° 25 (2017), Dafflon et Madiès AFD 2008 (fichier
      incomplet, à obtenir). (hérité l. 5638-5640)
- [ ] Livre arabe : chapitres 3 à 9 déclarés en commentaire dans `_quarto.yml`, à décommenter à la
      livraison de chaque traduction ; blocs repliés et libellés de figures à traduire —
      concerne la future édition arabe, pas le fr seul. (hérité l. 5608-5611)

### Chapitre 1 — Présentation

- [ ] Rien d'ouvert identifié après la mise en accord du 10 octobre 2026 (contenu confirmé présent
      dans `site/fr/finances_locales/index.qmd`). FAIT-REPERES, mentionné pour mémoire.

### Chapitre 2 — Les notions

- [ ] Notation à arbitrer pour tout le volume : symboles $B$, $R$, $\mu$ employés avec des sens
      différents selon les chapitres (base d'imposition vs recettes vs part communale).
      (hérité l. 5746-5749)
- [ ] Date de la Charte européenne de l'autonomie locale (1985 ou 1986) à vérifier sur Dafflon et
      Gilbert p. 17 et sur le texte de la Charte — le chapitre dit toujours 1986 sans trancher.
      (hérité l. 5752-5754 ; confirmé dans `site/fr/finances_locales/_notions.qmd` l. 3)
- [ ] Glossaire : 12 notions définies dans le texte sans entrée de glossaire (coopération,
      solidarité, responsabilité budgétaire, patrimoine administratif, déséquilibres locaux,
      effets de débordement, externalité fiscale, principe de dérivation, autonomie fiscale,
      péréquation verticale et horizontale, subventions d'incitation et correctrices) — confirmé
      absentes de `_glossaire.qmd`. (hérité l. 5755-5758)
- [ ] Lacunes de notions faute de source lue (épargne brute, dépendance aux transferts, fonds
      commun comme notion générale, établissement public) ; aucun exemple chiffré au chapitre.
      (hérité l. 5765-5767)
- [ ] Livre arabe : chapitre traduit avant le resserrement du 9 octobre, à retraduire ; 5 attributs
      `titre` des blocs à traduire. (hérité l. 5769-5770)

### Chapitre 3 — Histoire (1957-2026)

- [ ] Portée de la ligne de 1995 (« ajustement ») à trancher. (hérité l. 5798-5799)
- [ ] 2012 : neuf décrets à lire, aucun total pour l'année, prorogations non reliées aux
      élections de 2018. (hérité l. 5800-5802)
- [ ] 2011 : doublons de communes entre les 18 décrets, nombre de communes existant en 2011,
      huit décrets de nomination à détailler ; désaccord interne du chapitre (« dix » au texte
      contre « neuf » au résumé de la note) à trancher. (hérité l. 5803-5807)
- [ ] Durée d'un an des délégations spéciales : source (art. 161 du code électoral de 2009) à
      lire à l'image ou par OCR. (hérité l. 5808-5809)
- [ ] Lois organiques n° 85-43, 95-68, lois de 1975 et 1957 : dates d'adoption/effet, clauses
      d'avant 2008, décrets d'avant 1956 à obtenir. (hérité l. 5810-5816)
- [ ] Population : ventilation du recensement de 1956 par milieu non publiée, à obtenir ;
      publications d'origine des recensements de 1966-1994 absentes du portail, à obtenir ;
      nombre de communes aux dates intermédiaires à lire à l'image dans les annuaires
      statistiques ; aucune série à périmètre constant, part de la hausse due aux créations de
      communes non mesurée ; ventilation communal/non communal de 2024 non publiée.
      (hérité l. 5826-5840 ; confirmé non résolu dans `site/fr/finances_locales/_histoire.qmd`
      l. 433, « Le recensement de 1956 n'est pas ventilé par milieu »)
- [ ] Frise des réformes en tête du chapitre toujours en `TODO (rédacteur)` — confirmé dans
      `site/fr/finances_locales/_histoire.qmd` l. 29 (tableau des réformes en tient lieu).
      (hérité l. 5841-5842)

### Chapitre 4 — Compétences

- [ ] `_budgets.qmd` ne cite pas l'art. 9 du code de 2018 (obligation permanente sur les ressources
      ordinaires réalisées) ; décret d'application de l'art. 9 non cherché. (hérité l. 5878-5881)
- [ ] Approbation des délibérations : n° 95-68 et n° 2006-48 lus sur couche texte sans guillemets,
      à relire à l'image avant citation ; application de l'art. 44 de la loi organique des
      communes à l'autorisation des emprunts non établie ; durée des baux approuvés par le délégué
      en 1975 (art. 43, 3e tiret) non établie. (hérité l. 5886-5892)
- [ ] Dates d'effet : rectificatif de la loi n° 75-33 du 1er août 1975 sans date d'effet, numéros
      d'articles à relire ; loi organique n° 89-11, date non établie. (hérité l. 5893-5896)
- [ ] Mise en place du Conseil supérieur des collectivités locales non identifiée ; activité de la
      Haute instance des finances locales : rien d'établi. (hérité l. 5897-5901)
- [ ] Modificatifs et édition arabe de la loi n° 75-33, sort après 2018 ; qui adopte le budget
      communal et arrête un tarif depuis le 14 mars 2023 ; dépenses par fonction et part dans la
      dépense publique — aucune série identifiée, à obtenir auprès de la Haute instance.
      (hérité l. 5903-5908)
- [ ] Livre arabe : chapitre non traduit, 12 attributs `titre` à traduire. (hérité l. 5912)

### Chapitre 5 — Budgets et comptes

- [ ] Débats parlementaires des 12 et 15 décembre 2007 (loi organique n° 2007-65) hors corpus, à
      obtenir (pas de requête rejouable). (hérité l. 5965-5966)
- [ ] Nomenclature des dépenses du modèle de 2020 (p. 384 s., arabe) à lire à l'image ; édition
      spéciale arabe des modèles de 2008 à obtenir. (hérité l. 5967)
- [ ] Décrets des missions et programmes (art. 156) et du système comptable (art. 191) : à
      chercher au plein texte, non trouvés par recherche sur titres. (hérité l. 5968-5970)
- [ ] Vote des budgets communaux depuis la dissolution de 2023 non établi, à obtenir (décisions des
      secrétaires généraux, circulaires). (hérité l. 5971-5972)
- [ ] Code de la comptabilité publique (loi n° 73-81) et loi n° 68-8 (Cour des comptes) non lus ;
      emprunt avant 2018 absent du chapitre. (hérité l. 5976-5977)
- [ ] Plafond de moitié des rémunérations : comparaison prévisions/réalisations à faire à partir
      des prévisions par commune 2018-2023 dans `tunisia-data` — travail de données.
      (hérité l. 5978-5980)
- [ ] Écart entre agrégats et somme des budgets par commune (dépenses 2018-2019) non expliqué.
      (hérité l. 5981-5982)

### Chapitre 6 — Impôts sur les immeubles

- [ ] État du droit daté 2025 avec `TODO` de confirmation, alors que la LF 2026 est déjà
      inventoriée (aucun changement identifié) : titre et section à passer à 2026.
      (hérité l. 6028-6030)
- [ ] Rubriques des LF 2006 (art. 53, 56, 57) et LF 2009 (art. 33) encore paraphrasées, non
      relevées mot pour mot. (hérité l. 6031-6032)
- [ ] LF 2002, art. 88 : taux (1 % vs 0,75 %) et page (4260 ou 4261) à relire à l'image.
      (hérité l. 6033-6034)
- [ ] Art. 3 du code : six exonérations annoncées, cinq seulement énumérées — à vérifier.
      (hérité l. 6036)
- [ ] Taxe au profit du Fonds national d'amélioration de l'habitat avant 2005 et produit de la
      contribution depuis 2005, à obtenir ; décrets de 1902, 1919, 1920, 1948 à obtenir ; arrêtés
      communaux du prix de référence hors corpus ; portée du § 10 de l'art. 59 du décret-loi
      n° 2022-79 ; explication du produit de 2019 (76 MD). (hérité l. 6037-6040)
- [ ] Tableaux « fait main » de la contribution au fonds de l'habitat et des deux dégrèvements :
      la base de paramètres interne ne chiffre qu'une ligne sur deux (TODO rédacteur toujours
      présent dans `site/fr/finances_locales/_impots_immeubles.qmd` l. 415, 448).
      (hérité l. 5597-5599)

### Chapitre 7 — Impôts sur l'activité

- [ ] Loi n° 75-34, art. 9 : année de la date d'effet à confirmer sur l'édition arabe, à lire à
      l'image ; plafond de la taxe de 1976 à 1996 non lu dans les textes d'origine.
      (hérité l. 6041-6043)
- [ ] Décret n° 97-435 : couche texte à décoder ou à lire à l'image. (hérité l. 6046)
- [ ] Libellés arabes des tableaux engendrés : écart relevé pour `tcl_taux` 2013 entre le texte
      produit et l'art. 24 — décision humaine à prendre sur la reprise exacte des termes.
      (hérité l. 6047-6049)
- [ ] Doctrine administrative sur le « chiffre d'affaires brut local » 1997-2013, à obtenir ;
      produit de la taxe avant/après écrêtement depuis 2013 et série du montant écrêté, à
      obtenir. (hérité l. 6050-6052)
- [ ] Amnisties de 2012, 2019, 2024 et 2025 (objet, années, conditions) non détaillées ; loi
      n° 2006-25, décret-loi n° 2006-1, arrêté de calendrier 2026 à verser. (hérité l. 6052-6054)
- [ ] LF 1993, art. 38-39 : date d'effet non établie, édition arabe non relue ; décrets des zones
      touristiques municipales (n° 94-822 et compléments) non lus. (hérité l. 6056-6058)
- [ ] Décret-loi n° 2020-33 (auto-entrepreneur) : date d'effet et pages à relever, sans clé
      bibliographique. (hérité l. 6058-6059)
- [ ] LF 2023, art. 54 § 2 et 3, lus sur couche texte seulement, à relire à l'image.
      (hérité l. 6059-6060)
- [ ] Unité du maximum de la taxe sur les établissements non tranchée : par redevable ou par
      établissement, aucun texte ne le dit. (hérité l. 6072-6075)
- [ ] Tableau `tbl-fl-act-hoteliere` et tableau des forfaits : gardés faits main alors qu'une
      partie des valeurs est désormais dans la base de paramètres interne (TODO rédacteur toujours
      présent dans `site/fr/finances_locales/_impots_activite.qmd` l. 321, 366). (hérité l. 6060)

### Chapitre 8 — Taxes, redevances et autonomie fiscale

- [ ] Figure du produit des droits et redevances non faite ; nécessite la correspondance entre
      articles des budgets par commune et prélèvements du code (modèle du décret n° 2020-52 non
      lu) — travail de données dans `tunisia-data`. (hérité l. 6082-6085)
- [ ] Annexes des décrets de tarifs : aucune valeur transcrite (annexe 1998 rognée, à lire à
      l'image ; annexe 2016 à transcrire) ; six modificatifs du décret de 1998 connus par leur
      seul intitulé. (hérité l. 6086-6089)
- [ ] Avant 1998 : décret n° 90-1960, p. 1849-1853 à lire à l'image ; décrets n° 76-826, n° 95-1121,
      n° 58-234 connus par leur seul intitulé ; exception des déchets non ménagers en 2016 à
      confirmer. (hérité l. 6090-6096)
- [ ] Arrêtés de 1997 et 2003 (listes de communes des parkings) ; antécédents abrogés en 1997
      (décrets de 1887 à 1956, à obtenir ; loi n° 71-41) ; barème des parkings 2003 à relire à
      l'image. (hérité l. 6097-6103)
- [ ] Libellés arabes des tableaux engendrés et des deux figures (parkings, pénalité de retard) :
      édition arabe des articles non relue, à confronter. (hérité l. 6115-6117)
- [ ] Notes de lecture de `fig-fl-parkings` et `fig-fl-penalite-retard` : prolongent le dernier
      palier jusqu'en 2026 sans fiche dans `docs/recherches.yml` — à ouvrir pour l'art. 90 du
      code depuis 2003. (hérité l. 6118-6120)
- [ ] Qui arrête un tarif communal depuis le décret-loi n° 2023-9 : non établi ; délibérations
      tarifaires de 2019-2023 au *Journal officiel des collectivités locales*, hors corpus.
      (hérité l. 6121-6122)

### Chapitre 9 — Les transferts de l'État

- [ ] Décrets de répartition de la réserve de 1993-2013 (22 décrets) et réserve 2014-2017 :
      résultat de recherche nul, restent pist.tn et fascicules arabes sans texte exploitable.
      (hérité l. 6133-6134)
- [ ] Montant du fonds non vérifié pour 1979 (tableau des fonds spéciaux de la LF 1978 non
      localisé) et pour 1996-2017 (1998-2010 à vérifier dans le corpus) ; exécution 1976-1982 aux
      rapports de la Banque centrale, repérée non versée ; série votée sans vue au PIB avant 1992
      (bases non homogènes) ; vingt et une clés de LF au catalogue des données absentes de la
      bibliographie du volume — à verser par le bibliographe. (hérité l. 6135-6146)
- [ ] Montant annuel des subventions depuis 2018, LF 1977-1979 et arrêtés 1975-1983, montants de
      1990-1991 au profit de la caisse : à relire à l'image. (hérité l. 6147-6148)
- [ ] Tableaux des LF 2022-2026 (réserve, fonds d'appui) en pages image : OCR massif à prévoir
      (environ une centaine de pages par fascicule). (hérité l. 6148-6151)
- [ ] Montants du fonds 2023-2026 introuvables en ligne (finances.gov.tn renvoie 404) : décision
      déjà prise de ne pas les demander au ministère — reste à documenter si une autre source
      apparaît. (hérité l. 6153-6154)
- [ ] Base des proportions de 90 % et 10 % du fonds de coopération : non dite par la loi ; édition
      arabe du décret n° 2013-2797 à lire. (hérité l. 6155-6157)
- [ ] Décret du fonds d'appui et modificatif de l'arrêté après le 29 juin 2021 : non identifiés
      malgré plusieurs passes (fascicule n° 106 de 2026 en arabe à sonder sur pist.tn).
      (hérité l. 6158-6160)
- [ ] Ce que cherche la loi n° 2000-60 : débats du 8 juin 2000, à obtenir. (hérité l. 6161)
- [ ] Décrets et arrêtés de la caisse (n° 77-212 à n° 2016-367, loi n° 2001-56) non lus ;
      subventions d'investissement, programmes d'investissement communal et régionaux, dotation
      exceptionnelle 2011-2012 : aucune source primaire lue. (hérité l. 6162-6164)
- [ ] Divergence 82/50,8 MD du fonds en 1990 non tranchée (le JORT donne 80 MD votés).
      (hérité l. 6165-6167)
- [ ] Réserves du catalogue de données (`finances-locales-communes-agregats`,
      `finances-locales-bm-1985-2012`) à accorder avec le texte du chapitre (ligne 2018-2019 n'est
      plus la réserve ; écart de 1990 non tranché). (hérité l. 6168-6171)
- [ ] Libellé « PIB : base 2015 » de `fig-fl-lp-fccl` chevauche les courbes 2012-2014 — correction
      graphique à faire. (hérité l. 6172-6173)
- [ ] Code des collectivités locales : art. 9, 156, 191 et 392 restent à lire en arabe (38, 39, 52,
      146-151 et 155 déjà lus). (hérité l. 6174)
- [ ] Rapprochement des art. 6101/8002 des budgets communaux 2022-2023 avec les parts de 90 %/10 %
      du fonds : modèle lu, rapprochement chiffré reste à faire. (hérité l. 6175-6176)
- [ ] Programme 4 « Affaires locales » de la mission de l'Intérieur : la subvention de l'État au
      fonds n'y est pas identifiée par les tableaux — TODO explicitement conservé par l'auteur.
      (hérité l. 6177)

### Informel (volume XIII)

- [ ] Thèse de Ben Cheikh (2021) : deux valeurs pour 2018 (25,2 % et 26,9 %) non départagées.
      (hérité l. 6682)
- [ ] À obtenir : Ben Cheikh et Moisseron 2021 (chapitre Palgrave payant), version française de la
      résolution de la 21e CIST (2023), ITCEQ 2017, rapport de l'INS sur l'enquête de 1997,
      Charmes 1979 et 1981, OCDE ECO WP 1486, enquête micro-entreprises postérieure à 2016, note
      INS du 2e trimestre 2020 sans couche texte. (hérité l. 6685)
- [ ] À lire à l'image : figure 11 du rapport PNUD-OIT (étiquette 2018), tableau 12 de CRES-BAD,
      annexe de la 17e CIST. (hérité l. 6686)
- [ ] À demander : table de passage OIT-INS pour l'écart de 2019 (36,9 % contre 44,9 %).
      (hérité l. 6687)
- [ ] Glossaire : termes arabes non attestés (économie informelle, travail informel, économie non
      observée, économie souterraine, entreprise individuelle, enquête mixte, méthode du solde,
      MIMIC) à confirmer sur la version arabe des résolutions de la CIST, non disponible dans le
      corpus. (hérité l. 6688 ; confirmé non traité — `site/fr/informel/_glossaire.qmd` ne porte
      que le français et l'arabe « de travail », sans attestation signalée)
- [ ] Couverture sociale : aucun texte lu ne dit ce qui exclut les travailleurs des chantiers
      régionaux de la loi n° 2002-32 (TODO conservé au chapitre, confirmé dans
      `site/fr/informel/_couverture.qmd` l. 18). (hérité l. 6691)
- [ ] Décret n° 82-1026 du 8 juillet 1982 non relu (cité d'après le rectificatif du n° 66 de
      1982). (hérité l. 6691)
- [ ] Clé `loi70-34` absente de `informel/references.json` (présente dans caisses et
      cotisations_sociales) — confirmé absente des deux dépôts (précis et repères).
      (hérité l. 6691)
- [ ] `prestations_sociales/_matrice.qmd` (l. 66-71 des repères) cite « loi n° 94-28, art. 4 » pour
      l'affiliation facultative des non-salariés, alors que le chapitre de l'informel donne
      l'art. 9 — à faire vérifier par le rédacteur du livre des prestations sociales. Confirmé :
      citation inchangée dans `site/fr/prestations_sociales/_matrice.qmd` l. 55-71 et dans
      `precis/fr/informel/_couverture.qmd` l. 13 (art. 9). (hérité l. 6691)

## À porter depuis le précis

Constats complémentaires trouvés par diff entre `precis/fr/finances_locales/` et
`site/fr/finances_locales/` (repères), au-delà des points déjà listés comme OUVERT ci-dessus :
contenu rédigé dans le précis, absent du volume des repères.

- `precis/fr/finances_locales/_budgets.qmd` : deux lignes de source ajoutées au tableau des
  sources (classeur détaillé des budgets de la DGCT 2021 ; rapport annuel 2020 de la Haute
  Instance des finances locales, p. 51) et chiffres de rémunérations 2020 (619 MD) et 2021
  (672 MD) absents de la phrase correspondante des repères ; section entière « Dans les comptes »
  (`#sec-fl-budg-comptes`, rapprochement rémunérations/moyens des services/intérêts avec les
  comptes de la nation) absente du volume des repères.
- `precis/fr/finances_locales/_transferts.qmd` : sections « Dans les comptes »
  (`#sec-fl-transferts-comptes`) et « Des transferts budgétaires au chiffre des comptes »
  (`#sec-fl-transferts-passage`, rapprochement D.73/D.99 avec les budgets communaux) absentes du
  volume des repères.
- `precis/fr/finances_locales/references.json` : référence `hifl-rapport-annuel-2020` (rapport
  annuel 2020 de la Haute Instance des finances locales) absente de `site/fr/finances_locales/references.json`.

Ces trois ajouts ne correspondent à aucune ligne explicite de `backlog-precis-herite.md` dans les
plages traitées (travail postérieur au 18 novembre 2026, dernière date citée dans le texte) ; ils
sont signalés ici parce qu'ils relèvent du même volume et sont absents des repères.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| Neuf chapitres au format « ruptures / détail replié », domicile unique des références | FAIT-REPERES | Les 9 fichiers `.qmd` existent et sont au même état dans les deux dépôts (diff limité à rebranding et à 2 chapitres, voir ci-dessus) | l. 5584-5593 |
| Figures des deux barèmes de la taxe sur les immeubles (dinars courants et 2025) | FAIT-REPERES | `fig-fl-tib-prix-reference` et `fig-fl-tnb-tarif` présentes et commentées dans `_impots_immeubles.qmd` des repères | l. 5598-5599 |
| Tableaux engendrés (taux, prix de référence, pénalité de retard, parkings, TCL) | FAIT-REPERES | Scripts `generate_finances_locales_tables.py` et tableaux cités confirmés présents dans les deux dépôts, identiques | l. 5596-5598, 6110-6113 |
| Approbation des délibérations 1975-2018, raccords histoire/compétences du 10 octobre | FAIT-REPERES | Registres `tbl-fl-comp-1975`, `tbl-fl-comp-controle-articles` présents, renvois cohérents | l. 5600-5612, 5882-5890 |
| Art. 237 et art. 139 du code de 2018, art. 9 et 135 (compétences) | FAIT-REPERES | Tranché le 10/10/2026, `TODO` retirés des deux fichiers concernés | l. 5880-5882 |
| Terminologie التعديل/تسوية (régularisation/péréquation), LF 2021 | FAIT-REPERES | Tranché par l'humain le 2 novembre 2026, point clos dans le texte lui-même | l. 6177 |
| `r-lob-cl-seuil-approbation-apres-2017`, nomenclature art. 167 (décret n° 2020-52) | FAIT-REPERES | Fiche résolue, ancre retirée, décret cité dans `_budgets.qmd` des repères | l. 5953-5955 |
| Rémunérations 2020-2021 (HIFL, DGCT), section « Dans les comptes » (budgets, transferts) | FAIT-PRECIS-NON-PORTE | Présent dans `precis/fr/finances_locales/_budgets.qmd` et `_transferts.qmd`, absent de `site/fr/...` | (hors plage, trouvé par diff) |
| Volume informel : définitions, mesures, estimations, chapitre couverture | FAIT-REPERES | `_definitions.qmd`, `_mesures.qmd`, `_estimations.qmd`, `_couverture.qmd` identiques entre précis et repères | l. 6680-6684 |
| Rubrique « La compensation » (passage du 18 novembre 2026, PR #810-821) | HORS PÉRIMÈTRE | Ligne 6693 du fichier hérité porte sur le volume Compensation, pas Finances locales/Informel ; à traiter par le groupe compensation | l. 6693 |
| Alias arabes transitoires `precis/ar/references.json` | OUTILLAGE | Concerne l'édition arabe du précis (clés fondues en transition), infrastructure de traduction, pas le contenu fr | l. 6677-6678 |
| `alcools-tarifs` / `capsule-fiscale` engendrés vs relevé à la main | OUTILLAGE | Chapitre sur la compensation/droits de consommation, hors finances locales/informel | l. 6670-6675 |

## Reports et lacunes de cette reprise

- Plage « Les finances locales » (≈ 600 lignes, 9 chapitres très denses) : regroupée par
  chapitre plutôt que ligne à ligne ; les micro-faits secondaires (pages exactes de fascicules,
  sous-détails d'OCR) sont absorbés dans les puces plutôt qu'énumérés un par un. À reprendre
  ligne à ligne si un chantier précis le demande.
- Vérifications faites par grep ciblé uniquement (pas de lecture intégrale des `.qmd` de
  9 chapitres ni de l'historique git complet) : une partie des classements « OUVERT » n'a été
  confirmée que par échantillon (ex. chapitre 9, grep sur quelques identifiants seulement).
- Diff complet `precis/fr/finances_locales` vs `site/fr/finances_locales` fait au niveau fichier ;
  seuls `_budgets.qmd` et `_transferts.qmd` ont révélé un écart de contenu réel (rémunérations
  2020-2021, sections comptes) — les autres écarts (`_impots_activite.qmd`,
  `_impots_immeubles.qmd`, `_glossaire.qmd`, `_quarto.yml`, `references.json`) sont du
  rebranding socle ou de l'outillage de rendu, non du contenu.
- La ligne 6693 (passage du 18 novembre sur la compensation) est dans la plage demandée mais
  porte sur un autre volume : signalée en « hors périmètre », à transmettre au groupe qui traite
  la compensation.
- Ticket repères : aucune correspondance trouvée dans `precis-tickets-transferes.tsv` pour les
  numéros `#NNN` cités dans ces deux plages (ce sont des PR, pas des tickets) ; aucun numéro de
  ticket repères n'a donc pu être ajouté aux puces « Ouvert ».

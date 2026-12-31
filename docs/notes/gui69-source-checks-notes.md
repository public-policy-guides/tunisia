# Notes GUI-69 / Q435 b (2026-12-31)
Étape 0 : carte des sources locale non ouverte en détail (pas de `docs/chaines/carte-des-sources.md` trouvé) ; catalogue JORT non utile (lois, pas sources secondaires). IMF CR 21/44 (Article IV 2021) téléchargé via Wayback puis écarté : aucun taux IRPP/TVA (supprimé de copies/).
## Preuves (texte extrait, pdftotext)
- WB Tunisia Economic Monitor Fall 2024 (48 p.) : p.40 « enjoy reduced VAT rates (7 and 13 percent, below the general 19 percent rate) » ; p.41 « zero tax up to TD 5,000 per year, and then four rates ... from 26 percent to 35 percent for incomes above TD 50,000 » (règles 2023) ; p.45 « 2025 Budget Law ... top marginal PIT rate (for earnings above TD 50,000 per year) raised from 35 to 40 percent ».
- Min. Finances (finances.gov.tn/fr/apercu-general-sur-la-fiscalite, © 2019) : Tarif IRPP 0 % ; 5.000,001–20.000 : 26 % ; –30.000 : 28 % ; –50.000 : 32 % ; > 50.000 : 35 %. Identique à tables/bareme_2017.md du guide.
- CLEISS (cotisations au 1/1/2025) : VIS employeur 7,76 / salarié 4,74 / total 12,5 % ; total salarié 9,18 % ; employeur 16,97–20,57 % (= 16,57 + AT/MP 0,4–4) ; indépendants 14,71 % (aussi dans _taux_global, sec-cot-coin).
- SSA SSPTW Africa 2019, Tunisia p.1 : insured 4.74 %, employer 7.76 % (somme 12,5 %).
- ITCEQ n°39 (2016), p.9 : tableau 1 CNSS 2009-2013 : employeur 16,57, employé 9,18, pensions 7,76/4,74 ; tableau 2 CNRPS retraite 2011-2013 : employeur 12,5, employé 8,2 (sommes 20,7 = « taux légal global 20,7 % en 2012 » du chapitre, calcul 12,5+8,2).
## Désaccords à signaler (modèle/guide vs source)
- ITCEQ tableau 2, part employeur 2006-2009 : 8,2 / 8,8 / 9,4 / 10,0 ; guide (cnrps_employeur.md) : 9,7 (juil. 2006) / 10,3 / 10,9 / 11,5. Part employé 2006-09 : ITCEQ 6,0/6,4/6,8/7,2, guide 7,0 (2004-06), 7,4 (2007), 7,8 (2008), 8,2 (2009) : même écart. Écarts non instruits (2011-2013 concordent) ; à examiner.
- WB p.45 : « 35 → 40 % au-delà de 50 000 D » ; guide : 38 % de 50 000 à 70 000 D, 40 % au-delà de 70 000 D (LF 2025 art. 36, confirmé par cabinets PKF/WMC). Le résumé WB est simplifié ; ne pas utiliser pour 2025.
- CNSS 2026 : un site tiers (aisysnext) évoque +0,5 pt par côté ; non vérifié, hors périmètre (guide : 16,57/9,18 depuis 07/2009).
## Accès
cnss.tn : wget renvoie vide, web_fetch échoue (la page « cadre légal » donne 16,57/9,18/25,75 d'après la recherche : annonce, non ouverte). IMF : 403 direct, Wayback OK. ITCEQ : URL d'origine 404, copie Wayback 20260610094020 (id_, 767 781 o, 30 p., pdfinfo OK). Le site finances.gov.tn est une copie HTML (sha256 ci-dessus), pas un PDF.

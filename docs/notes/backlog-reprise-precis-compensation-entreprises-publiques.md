# Backlog repris du précis — compensation-entreprises-publiques

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Source : `docs/notes/backlog-precis-herite.md`, lignes 3452 à 5564 (sections « La compensation »,
« Les entreprises publiques » et son sous-chapitre « Le transport public »). Trié le 2026-12-05.
Vérification : `site/fr/compensation/` et `site/fr/entreprises_publiques/` des repères (le second
en cours de restructuration de forme par une autre session, non commitée — lu seul, non modifié),
`docs/notes/backlog-entreprises-publiques.md`, et `git log` du précis sur
`precis/fr/compensation` et `precis/fr/entreprises_publiques` depuis le 26 novembre 2026 (aucun
commit : le contenu de ces deux volumes dans le précis n'a pas bougé depuis la copie du 27
novembre vers les repères — aucun « À porter » trouvé pour ce périmètre).

## Ouvert

### La compensation — institution, dotation, prélèvements (l. 3452-3665)
- [ ] Dotation budgétaire à la Caisse : montant encore manquant pour 1988-1990, 2000, 2001 et, au
  sens strict, les cinq années précédentes ; recettes propres après 1999, charges par produit de
  1984/1989-1991/1994, prêts du Trésor par année non établis (hérité l. 3628).
- [ ] Prélèvements à l'importation 1990-2010 au profit de la Caisse : restent les suspensions de
  2001-2002, les décrets non titrés « prélèvement », ceux d'après 2010 et le produit annuel
  (hérité l. 3637).
- [ ] Caisse comme fonds spécial du Trésor : dater la disparition de la subvention du tableau des
  fonds spéciaux (1995-2000 restent à lire) (hérité l. 3645).
- [ ] Rupture de 2015 : subvention indirecte 2013-2014, bénéficiaires 2013/après 2016, recettes de
  commercialisation 2019-2025, acte formalisant la séparation, régularisation des impayés de 2016
  — non établis (hérité l. 3663).
- [ ] Prix à la pompe : ajustements 1997-2001 non établis, prix mensuels avant novembre 2007,
  ajustements du pétrole lampant et de la bouteille de gaz avant 2008, tarifs de la taxe unique
  après 1981 (hérité l. 3670).
- [ ] Avant 1956 : décret du 2 octobre 1942 et celui du 12 août 1943 non localisés ; édition
  française du JOT 1941-1947 bloquée par Gallica (403), à obtenir autrement (hérité l. 3592).
- [ ] 1956-1969 : montants des redevances (huiles, sucre, acier) et tableau F de la LF 1970,
  connus par OCR seul, à relire à l'image ; aucune série du compte avant 1970 (hérité l. 3601).

### La compensation — électricité, gaz, carburants (l. 3666-3822)
- [ ] Électricité et gaz : actes tarifaires non identifiés au JORT depuis 1992 (oct. 1993, juin
  1994, août 2001, avril 2003, mai 2004, 2014) ; grille basse tension du 1ᵉʳ janvier 2014 et
  grille résidentielle de mars 2013 à obtenir ; décret remplaçant la liste après la loi
  n° 2015-36 non identifié (hérité l. 3696).
- [ ] Figure `fig-compensation-facture-electricite` : TVA et surtaxe municipale à reconstituer ;
  subvention d'exploitation de la STEG 2017-2021 non relue (hérité l. 3696).
- [ ] Tableau `tbl-compensation-eg-cout-one` : révision d'édition 2023/2024 sur deux cases (élec et
  gaz) à trancher en revue — garder l'édition d'origine ou la plus récente (hérité l. 3531).
- [ ] Prix à la pompe en dinars constants : vue non faite, règle de déflatage à écrire avant de
  tracer (hérité l. 3543).
- [ ] Séries STEG achat gaz/coût électricité : quantité de gaz déduite de la facture combustible
  imprécise (gaz + fuel + gazole) ; subvention d'exploitation 2017-2021, coût du combustible au
  kWh 2013-2023, prix FOB de l'ETAP (2005, 2008-2014), états financiers STEG 2024 introuvables
  (hérité l. 3759 et 3765).
- [ ] Prix du gaz par source de la STEG : prix de Miskar 1996-2022, prix contractuel/additionnel
  SONATRACH, valorisation de la redevance après 2014, rapport ETAP 2020, aucune figure tirée pour
  l'instant (hérité l. 3784).
- [ ] Structure des prix des carburants : structure du 1ᵉʳ avril 2018, droits et marges du 6
  février 2021, montant budgétaire par produit pétrolier (aucune publication officielle), aucun
  « arrêté interne » de prix en ligne (hérité l. 3793).
- [ ] Études d'impact (INS-CRES-BAD 2013, BM 2013, DT 2015/2017) : tableaux à contrôler cellule
  par cellule, outil de simulation Araar-Verme 2012 non ouvert, rien sur l'alimentaire après 2010
  (hérité l. 3806).

### La compensation — produits de base, redevance, divers (l. 3823-3864)
- [ ] Produits de base (`_produits_base.qmd`) : textes de fin de subvention 1992-1999 (piste
  décret 94-1742), décisions ministérielles sur le prix réduit depuis 1991, bénéficiaires de
  l'écart 2018-2023, concession d'huile de l'ONH — à obtenir (hérité l. 3823).
- [ ] Redevance de compensation : produit annuel par volet non établi ; rétroactivité de la
  redevance de 2 D par nuitée (oct.-déc. 2013) ; JORT n° 148 de 2025 (arabe) sur l'affectation du
  produit, non vérifié (hérité l. 3863).

### Le transport public (`_transport.qmd`, premier jet non relu — l. 5452-5564)
- [ ] Chapitre entier non relu par l'humain (premier jet du 11 octobre 2026) : à faire relire
  avant publication (hérité l. 5452).
- [ ] Tarifs entre février 2000 et novembre 2007, et actes des relèvements d'août 2010 et juin
  2021 : aucun acte trouvé au JORT (hérité l. 5540).
- [ ] Subvention du transport par société : budgets du ministère du Transport 2018-2026 à
  collecter sur finances.gov.tn et gbo.tn ; rapprochement avec le poste « interventions » fait
  pour 2016 seulement (hérité l. 5544).
- [ ] Sociétés régionales de transport : ni voyageurs, ni recettes, ni couverture des charges
  disponibles (hérité l. 5549).

### Entreprises publiques — comptes consolidés, flux croisés (l. 3865-4081)
- [ ] BH : exercice 2024 (rapport corrompu, à retélécharger) ; régénération du script non rejouée,
  à confirmer au prochain passage avec le PDF (hérité l. 3867).
- [ ] Lacunes des comptes (25 sigles sans compte en ligne, 12 sans opinion CAC) : quatre questions
  à poser à l'équipe Banque mondiale, effectivité de l'art. 14 de la loi n° 89-9 à vérifier
  (hérité l. 3886).
- [ ] Comptes consolidés des cotées : vérifier page par page (STAR, STB, BNA, BTE, Tunisair,
  Ciments de Bizerte, SOTUMAG, Tunis Re, BH) si la Bourse publie un état consolidé ou individuel,
  et verser les manquants dans `tunisia-data` (hérité l. 3896-3902).
- [ ] Essai de consolidation de la STB 2018-2021 : seule la banque mère a des chiffres détaillés ;
  voie retenue (états consolidés de la Bourse) non encore exécutée (hérité l. 3902).
- [ ] Plan d'exécution BNA 2023 (flux intra-publics) : étape 5 faite, étapes 1 à 8 restantes
  (périmètre de consolidation, dividendes des filiales, tableau des flux BNA-État-entreprises)
  (hérité l. 3904).
- [ ] Emprunts garantis par l'État publiés au JORT : relevé texte par texte non commencé (accès au
  corpus JO et au réseau indisponibles en session cloud) (hérité l. 3904, avant-dernier §).
- [ ] Emprunts non garantis : aucune piste testée (prospectus CMF, dette extérieure BCT/Banque
  mondiale) (hérité l. 3904, dernier §).
- [ ] Deux notes du ministère des Finances de juin 2020 (créances/dettes de 71 entreprises) pas
  encore citées dans le volume (hérité l. 3904, fin).

### Entreprises publiques — clôture budgétaire, versements, avant 1987 (l. 3938-4081)
- [ ] Chapitre « Restructurer » : réalisation du fonds 1986-2003 (rapports de clôture absents),
  recettes du fonds 2012-2016 non lues, montants souscrits par banque et emploi des 133 MD non
  répartis en 2015 à obtenir, section « Ce qu'en dit l'économie » pas écrite (hérité l. 3938).
- [ ] 2010-2024 (clôture) : transferts par entreprise 2010-2015 non établis, rapports de clôture
  2010 et 2017 introuvables, encours 2020 et 2024 absents, dividendes 2023 (pétrolier/non
  pétrolier) non arbitrés (hérité l. 3972).
- [ ] 2003-2009 (versements, part BCT) : écarts non expliqués entre la part BCT et la ligne de
  budget de la gestion suivante (plusieurs exercices, 5 à 15 MD) ; 811 MD de bénéfices 2008
  CPG/GCT gardés hors budget selon la Cour, rapport de clôture 2010 à obtenir (hérité l. 4002).
- [ ] Avant 1987 (et avant 2016 pour les transferts par entreprise et l'encours) : aucune série ;
  pistes non ouvertes (lois de règlement JO, Cour des comptes, plans de développement) (hérité
  l. 4032).
- [ ] Transferts par établissement : 2017 manquant (traduction française omet le bloc du ministère
  du Commerce) ; bénéficiaire de l'écart 191-307 MD/an entre « produits de base » et les offices
  des céréales et de l'huile non établi (hérité l. 4060).

### Entreprises publiques — énergie (CTF, STIR, SNDP, SOTRAPIL, ENR) (l. 4111-4215, 5181-5212)
- [ ] CTF : texte de création et garanties de l'État non identifiés ; actionnaires publics non
  nommés par l'édition LF 2021 ; comptes publiés à obtenir (hérité l. 4117).
- [ ] STIR : fonds propres de fin 2020 contradictoires entre éditions (−1 282,9 vs 171,2 MD), non
  expliqué par le rapport ; comptes publiés à obtenir (hérité l. 4144).
- [ ] SNDP : signe du résultat net 2019 contradictoire entre éditions ; comptes publiés
  trancheraient (hérité l. 4179).
- [ ] SOTRAPIL : texte de création et de concession des deux oléoducs non identifié ; décret
  d'autorisation des oléoducs Bizerte-Radès et Radès-aéroport non identifié (hérité l. 5181).
- [ ] ENR/photovoltaïque : deux figures à produire (`fig-ep-enr-ensemble`,
  `fig-ep-enr-trajectoire`), part ENR 4,6 % (2024) non sourcée de première main, décrets-lois de
  décembre 2021 des concessions « 500 MW » non nommés/datés (hérité l. 4111 ; TODO encore présent
  dans `site/fr/entreprises_publiques/_energie.qmd` l. 198 et 269 au 2026-12-05).

### Entreprises publiques — offices et industrie (l. 4216-4454)
- [ ] Office des céréales : décrets de campagne — annexes, articles sur les collecteurs, décisions
  du ministre sur les prix réduits non trouvées au JORT ; comptes publiés à obtenir (hérité
  l. 4216).
- [ ] ONH : prêt garanti payé par l'État 2013-2023 non identifié ; texte de la concession
  d'approvisionnement en huile subventionnée non identifié (hérité l. 4628).
- [ ] Office du commerce : texte fondant l'exclusivité d'importation (sucre, café, thé) avant 1989
  non identifié (hérité l. 4658).
- [ ] Régie des alcools / MTK : textes antérieurs demandant OCR ou lecture à l'image ; comptes
  publiés des deux établissements à obtenir (hérité l. 4685).
- [ ] Pharmacie centrale : 192 MD (LFC 2021) et 200 MD/an (LF 2022-2023) de dettes de structures
  sanitaires non rattachés à un article précis ; renvoi au volume « La santé » resté en TODO
  (hérité l. 4716).
- [ ] Office des terres domaniales : créance abandonnée en 2004 (135,375 MD) d'origine non établie
  (hérité l. 4788).
- [ ] CPG/GCT : texte de constitution du Groupe chimique (fusion SIAPE/SAEPA) non identifié ;
  convention de 1897 et textes antérieurs à 1956 hors du corpus local (hérité l. 4299).
- [ ] El Fouladh, Ciments de Bizerte, Ciments d'Oum El Kélil, SNCPA, AFI : statuts/acte de
  constitution et part de l'État non établis pour plusieurs ; comptes publiés à obtenir pour
  toutes (hérité l. 4338-4454).

### Entreprises publiques — transports (l. 4449-4627, 5149-5180)
- [ ] Tunisie Autoroutes : écart de dette non expliqué (1 707,2 MD en LF2020 vs 325,7 MD en
  LF2022) ; acte de constitution (13 mai 1992) non identifié au JORT (hérité l. 4449).
- [ ] Transtu : création de la Société du métro léger non identifiée ; prise en charge des dettes
  envers la SNDP et AGIL sans texte identifié (hérité l. 4449).
- [ ] CTN : effectifs LF 2022 inférieurs d'environ 400 agents sans cause établie ; comptes publiés
  à obtenir (hérité l. 4511).
- [ ] Tunisair/RNTA : décret du 18 juillet 1957 absent du corpus, à obtenir ; Tunisair Express sans
  texte identifié (hérité l. 4532).
- [ ] ATTT, OACA : ce que couvre la « contribution aux ressources propres de l'État » non établi ;
  exonérations OACA 2012-2016 et 2022-2023 sans texte (hérité l. 4564, 4593).
- [ ] SRT Sfax/Bizerte : textes de création et statuts (sociétés anonymes, hors JORT) à obtenir ;
  part de l'État/communes dans le capital non établie (hérité l. 5149).
- [ ] OMMP : part de l'État dans les bénéfices par exercice (seul le cumul 2021-2023 est versé)
  (hérité l. 4484).

### Entreprises publiques — secteur financier, habitat, autres (l. 4822-5148)
- [ ] STB/BH/CPSCL : filiation Société tunisienne de banque populaire (1956) → STB à établir ;
  texte de fusion 2000 avec BNDT/BDET non identifié (hérité l. 4822).
- [ ] BNA/BFPME/BTS : fusion BNA/BNDA (loi n° 83-19) sans texte identifié ; statuts de la BFPME
  (2005) à identifier (hérité l. 4864).
- [ ] SPROLS/SNIT/ARRU/SOGEMT : textes de création, forme juridique et part de l'État non
  identifiés pour plusieurs (SOGEMT notamment) ; comptes publiés à obtenir (hérité l. 4943-5033).
- [ ] Tunisie Trade Net : rôle exact dans le système douanier non nommé par aucun texte lu ; texte
  de création et statuts non identifiés (hérité l. 5051).
- [ ] Office national des postes / Tunisie Télécom : nature du total des passifs non dite par les
  fiches ; texte d'ouverture du capital de Tunisie Télécom (2006) non identifié (hérité l. 5076,
  5115).

### Entreprises publiques — statut, gouvernance, registres transversaux (l. 5213-5451)
- [ ] Gouvernance/Cour de discipline financière : rapports après 2009 restent à trouver pour
  2019 (JORT n° 83, absent de pist.tn) ; condamnations 1999-2009 à compter arrêt par arrêt
  (hérité l. 5243).
- [ ] Plafond des garanties 1958-2015 : gestion 1960 et décret du 29 juin 1957 absents du corpus,
  à obtenir sur pist.tn ; lois de finances complémentaires 1969-1991 à lire en entier (hérité
  l. 5274).
- [ ] Budget d'équipement et total de l'État avant 1986 : lois n° 84-3, 81-70, 82-27, 83-81 non
  localisées pour le plafond ; écart de 1974 (167,9 vs 160,4 MD) non résolu (hérité l. 5337).
- [ ] Céder (privatisation) : écart de 3 MD sur le total tourisme/artisanat non expliqué ; mode de
  cession de l'ONP et de la SOCOMENA non énoncé ; cessions depuis 2009 non traitées opération par
  opération (hérité l. 5363-5379).
- [ ] Statuts, schémas et calendriers annexés non publiés au JORT (CTN, SRT Sfax/Bizerte,
  SOTRAPIL, TTN) : à demander aux sociétés ou aux Archives nationales (hérité l. 5235).
- [ ] Quatre fiches d'économie (contrainte budgétaire molle, garanties, privatisation,
  restructuration bancaire) : prêtes mais sections « Ce qu'en dit l'économie » des chapitres
  transferts/garanties/cessions/restructurer pas encore écrites (hérité l. 5421 et suivants).
- [ ] Effectifs : aucun total homogène pour 2021 ni avant 2018 ; rapport de l'Unité de suivi,
  source des 117 416 employés de 2010 cités par la Banque mondiale, toujours non obtenu (hérité
  l. 5221, tableau des lacunes).
- [ ] Pages arabes : la loi n° 89-9 et ses modificatifs n'ont été lus qu'en français ; édition
  arabe à lire en OCR pour confirmer la terminologie de cession (hérité l. 5406).

## À porter depuis le précis

Aucun élément à porter pour ce périmètre : `git log` sur `precis/fr/compensation` et
`precis/fr/entreprises_publiques` dans `~/projets/precis-socio-fiscal-tunisie` ne montre aucun
commit depuis le 26 novembre 2026. Le contenu de ces deux volumes dans le précis est identique à
celui copié dans les repères le 27 novembre 2026 ; le travail plus récent du précis (29 novembre
+ 1 commit, confirmé par `git log -1` → commit du 4 décembre 2026 sur la diffusion) ne touche pas
ces volumes.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| Montants STEG/ETAP/banques/ARRU à recouper, second passage | DEJA-SUIVI | `backlog-entreprises-publiques.md`, « Vérifications restantes » | l. 4082 et s. |
| Décret n° 2016-1393 (STIR), montant à recouper | DEJA-SUIVI | même backlog, item identique | l. 4144 |
| Loi n° 2015-12, pagination française | DEJA-SUIVI | même backlog, item identique | l. 5111 (registre STIR) |
| Fascicules JORT 1993 n° 28 et 86 sans couche texte (garanties) | DEJA-SUIVI | même backlog, item identique | l. 3696 |
| Figdata non confrontées (ONAS, Ciments de Bizerte, Ciments d'Oum El Kélil, AFI, résultats cotées) | DEJA-SUIVI | même backlog, item identique | l. 4262, 4366, 4395, 4756 |
| `fig-ep-enr-trajectoire` / `fig-ep-enr-ensemble` à produire | DEJA-SUIVI | backlog EP « signal 1 » énergie + TODO encore présent dans `_energie.qmd` | l. 4111 |
| Redondance « Ce que la loi lui confie » des offices | DEJA-SUIVI | backlog EP « signal 1 » offices | l. 4216-4788 (chapitre offices) |
| Forme du volume : segmentation en chapitres sectoriels | FAIT-REPERES | `site/fr/entreprises_publiques/` compte déjà `_transports`, `_offices`, `_secteur_financier`, `_energie`, `_industrie`, `_eau_communications`, `_autres_entreprises`, `_restructuration`, `_cessions`, `_garanties`, `_recettes`, `_statut`, `_transferts`, `_emploi_comptes`, `_longue_periode`, `_etudes`, au-delà des neuf chapitres tranchés le 27/10/2026 | l. 5381, 5398 |
| Tunisie Trade Net devient le titre de « Les autres entreprises » | FAIT-REPERES | confirmé par présence de `_autres_entreprises.qmd` restreint, décrit comme fait (PR #721) | l. 5444 |
| Sources par entreprise repliées par chapitre | FAIT-REPERES | décrit comme fait (PR #662) dans le texte hérité lui-même | l. 5448 |
| Céder (modes de cession, bilan 1987-2009) | FAIT-REPERES | section `#sec-ep-cessions-modes` décrite comme complétée le 27/10/2026, vérifiable dans `_cessions.qmd` | l. 5363 |
| Chapitre « Restructurer » ouvert et structuré | FAIT-REPERES | `_restructuration.qmd` existe (171 lignes), TODO internes recensés séparément dans « Ouvert » | l. 3938 |
| Restructuration de forme en cours (industrie pilote, transports/offices/secteur financier à scinder) | DEJA-SUIVI | objet exact de `backlog-entreprises-publiques.md`, chantier 2026-12-05 en cours (non commité) | — (hors plage) |
| Libellés arabes des figures de compensation et d'entreprises publiques | OUTILLAGE | traduction différée, relève du chantier d'édition arabe du socle, pas un contenu à rouvrir ici | l. 3511, 3696, 4111 |
| Déclaration des chapitres dans `precis/ar/compensation/_quarto.yml` | OUTILLAGE | édition arabe du précis, infrastructure propre à ce dépôt déprécié | l. 3457 |
| Doublon bibliographique `lf-2019`/`loi2018-56-lf2019` | FAIT-REPERES | fondu le 23 octobre 2026 d'après le texte hérité lui-même | l. 3696 |
| Tableau `tbl-compensation-eg-cout-one`, six cases vides 2019-2021 | OBSOLETE | lacune définitive actée par la légende du tableau (« case vide = valeur non publiée »), explicitement marquée « à NE PAS rouvrir » | l. 3522 |

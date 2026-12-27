# Backlog repris du précis — transverse

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Source : `docs/notes/backlog-precis-herite.md` (copie verbatim du backlog du précis, 2026-12-05),
plages traitées lignes 31-289 (Reprise 29-30 novembre ; Vue budgétaire ; Rétropolation des
comptes de la nation ; Partage de la valeur ajoutée ; Réglages GitHub ; À revérifier sur le
poste ; Chantier transversal ruptures ; Vue d'ensemble) et lignes 6179-6678 (Forme des
chapitres ; Budget de l'État annexe ; PIB annexe ; Volume de cadre ; Ce qui traverse les
livres ; Suite proposée). Tri fait le 2026-12-05, par vérification ciblée (grep) dans
`site/fr/*.qmd`, les annexes et `docs/notes/backlog-*.md` des repères, et dans `precis/fr/...`
quand utile.

## Ouvert

### Comptes de la nation, rétropolation et dialogue avec le comptable national
- [ ] Trouver un contact comptable national pour faire valider la reconstruction des comptes
  (envoi des questions restées sans réponse). Aucun nom connu lors de la copie. (hérité l. 35)
- [ ] Obtenir le CD de la base 1997 de l'INS (série 1997-2007) pour tester un raccord entre les
  bases 1983, 1997 et 2015 sur au moins trois années définitives communes. (hérité l. 59-60)
- [ ] Rétropolation : compléter la suite du tableau 4.1 d'UNdata (D.41, D.211 absents même dans
  les annuaires 2009-2012 retrouvés) et obtenir des tableaux des ressources et des emplois pour
  rétropoler les opérations de répartition (D.1, D.5, D.61, D.62). (hérité l. 62-65)
- [ ] Décisions sans source de la reconstruction des comptes à trancher avec le comptable
  national (ex-C2, C8, C9, C11, C17, C22, QC27) ; C11 et C22 vont à l'encontre de la pratique
  établie (DQAF 3.3.1 ii ; SCN 2008 § 18.11). (hérité l. 40, 109-110)
- [ ] Passage budget vers SCN : huit questions (QC34-QC41) à instruire, trois clés
  bibliographiques à créer (FMI 2016, 2021, guide de compilation GFS 2011), rapports de la Cour
  des comptes sur la clôture du budget 2009-2024 : un seul lu (2023). (hérité l. 41)
- [ ] Voté des recettes avant 2013 : dépouiller le tableau A des lois de finances au *Journal
  officiel*, loi par loi depuis 1959 (gros chantier documentaliste, non prioritaire). (hérité l. 42)

### Vue budgétaire
- [ ] Outil de reconstruction du budget de l'État (recettes par nature, dépenses par nature et
  par mission, solde) comparable à une vue par les comptes de la nation, contrôlé contre les
  lois de finances et de règlement. Dans les repères, le chantier `annexe-budget-desagregation`
  (deux vues de désagrégation des dépenses, `site/fr/annexe-budget-etat.qmd#sec-bud-desagregation`)
  est déjà plus avancé que ce que décrit le précis (« non engagé ») mais reste marqué
  **BROUILLON, à relire** à quatre endroits du fichier : c'est la suite concrète à reprendre.
  (hérité l. 47-51)

### Réglages et process propres au précis (à examiner pour les repères)
- [ ] Reprendre, pour les repères si pertinent, la page publique des questions ouvertes au
  comptable (`/qa/`, hors menu, `noindex`) et son script de synchronisation des réponses : dans
  les repères, aucune trace de `qa-decisions-sans-source.md`, `qa-choix-sources.md` ni de page
  `/qa/`. Les 30 issues `question-comptable` (#925-954 du précis) ont déjà leurs tickets repères
  (#15 à #44, `docs/notes/precis-tickets-transferes.tsv`) : ne pas rouvrir ce point sans vérifier
  d'abord l'état de ces tickets. (hérité l. 86-113)

### Chapitre TVA (format « ruptures au premier plan »)
Le format et le contenu du chapitre `_tva.qmd` des repères sont déjà alignés sur le résultat du
chantier décrit aux lignes 158-265 (`chronologie-repliable`, `domicile-unique`,
`fig-tva-rendement`, `fig-tva-prevu-realise` tous présents). Restent, vérifiés présents tels
quels dans `site/fr/fiscalite/_tva.qmd` :
- [ ] Prévision chiffrée du point de taux de 2018 (313 MD/an, exposé des motifs PLF 2018) toujours
  en `TODO (rédacteur)`, faute de série d'évolution. (hérité l. 174-176, confirmé ligne 239 du
  `.qmd` des repères)
- [ ] Sigle **DGCPR**, cité tel que la source (FMI 2013) l'écrit, toujours sans développement
  établi. (hérité l. 230-231, confirmé ligne 948 du `.qmd` des repères)
- [ ] Version arabe du chapitre TVA (`site/ar/fiscalite/_tva.qmd`) toujours sans aucun bloc
  `chronologie-repliable` (0 occurrence) : reste dans l'ancienne structure, à retraduire en
  entier si les repères poursuivent une édition arabe active. (hérité l. 232-234)
- [ ] Numéros 2014 (achats en espèces) et 2016 (facture électronique) toujours portés « rupture »
  dans les registres alors que le plan les donnait pour « possibles » : classement à confirmer.
  (hérité l. 200-201)
- [ ] Taxe rapportée à la consommation privée (série à verser) et décomposition des dépenses
  fiscales de TVA par forme : non faites. (hérité l. 226)

### Forme des chapitres (plan type)
- [ ] `_impot_fortune.qmd` : traduction arabe à déclarer dans le `_quarto.yml` AR (pas de série de
  rendement, case volontairement vide). (hérité l. 6195)
- [ ] `_droits_consommation.qmd` : la chronologie du périmètre reste un tableau sans récit
  texte par texte — signalé, non confirmé comme un vrai manque. (hérité l. 6196)
- [ ] `_regime_indiciaire.qmd` : conversion « ruptures au premier plan » du 8 octobre 2026 à
  relire. (hérité l. 6199)

### Annexe budget de l'État (`annexe-budget-etat.qmd`, déjà publiée dans les repères)
- [ ] Série votée titre I (`jort-lf-budget-ordinaire`) : s'arrête en 1986 ; à étendre par lecture
  des lois de finances 1987+ ou assumer le pivot voté→réalisé (parti retenu). (hérité l. 6248-6251)
- [ ] Pas de série longue des recettes totales ni du déficit/de la dette dans l'entrepôt : à
  sourcer (ministère des Finances, BCT) si le récit entrées/sorties doit être bouclé. Vérifier
  d'abord `annexe-dette-publique.qmd`, déjà présente dans les repères, avant de considérer ce
  point encore ouvert. (hérité l. 6252-6254)
- [ ] Report d'entrée en vigueur de la loi organique du budget de 2019 (2028 ou 2029) non
  confirmé : ouvrir une fiche de recherche avant d'écrire une date. (hérité l. 6255-6258)
- [ ] Titres et pages arabes de `loi-60-1-lob` et `loi-org-2004-42-lob` non relevés sur le
  fascicule ; pages françaises de la loi organique de 2019 à relever si citation par `p.`
  souhaitée. (hérité l. 6260-6262)
- [ ] Glossaire à compléter : loi de finances, loi de règlement, titre I/titre II, mission et
  programme, pression fiscale. (hérité l. 6266-6267)
- [ ] Mise en conformité volume par volume : poser l'accroche « part du budget » dans les
  sections longue période (entreprises publiques, compensation, rémunérations publiques,
  finances locales, retraites et caisses, santé, éducation) vers l'ancre adaptée de l'annexe.
  (hérité l. 6268-6271)
- [ ] Version arabe de `annexe-budget-etat.qmd` et relecture arabe des quatre figures : à faire
  si les repères maintiennent une édition arabe active. (hérité l. 6273-6275)

### Annexe PIB (`annexe-pib.qmd`, déjà publiée dans les repères)
- [ ] Mise en conformité des emplois du PIB non conformes ou partiels listés par volume :
  rémunérations publiques (5 emplois, bases mélangées, « base 2010 » inexistante) ; CNSS
  1990-2004 (6 figures, rupture de 2002 non tracée : caisses, cotisations, prestations
  familiales, retraites RSNA) ; retraites (barème d'actualisation, années de réserve d'avant
  1993) ; finances locales (points 1985-1991 et 1976-1995 sans base dite). À vérifier si déjà
  repris lors de la bascule du volume correspondant dans les repères avant de garder ce point.
  (hérité l. 6318-6349)
- [ ] TVA — écart recette/prévision (`fig-tva-prevu-realise`) : prévisions avant 2001 à lire en
  image (OCR) ; écart LF 2012 vs bulletin d'exécution à expliquer ; périmètre brut/net de la
  rubrique « TVA » du classeur à établir ; LFC 2011/2012 absentes du classeur ; valeurs
  2002-2004 et 2025 du PIB non rattachées à une base. (hérité l. 6304)
- [ ] Reste non établi sur le PIB (note § 5, L1-L9) : comptes d'avant la base 1983, CD de
  l'édition 2005-2009, méthode du recalcul 2010-2014, base du PIB de la revue des dépenses
  publiques 2020, origine des valeurs 2002-2004 du ministère, PIB définitif base 1997
  2018-2020, termes arabes de « rétropolation » et « changement de base ». (hérité l. 6383-6389)
- [ ] Version arabe de `annexe-pib.qmd` (page absente) et liens de pied de page / `index.qmd`
  arabe à ajouter une fois traduite. (hérité l. 6391-6397)

### Volume de cadre (partie 0, comptabilité nationale)
- [ ] Ouvrir le chapitre « Histoire de la comptabilité nationale » du futur volume de cadre
  macroéconomique, à partir de la seule matière existante (annexes PIB et comptes de la nation,
  notes de travail associées). Non fait tant que ce volume n'est pas ouvert. (hérité l. 6412-6425)

### Ce qui traverse les livres
- [ ] Guide méthodologique de l'économiste (« Ce qu'en dit l'économie ») : à tenir à jour à
  chaque revue annuelle si les repères reprennent ce rôle éditorial. (hérité l. 6429)
- [ ] Dates restées à l'ancienne règle (dépôt + 5 jours, textes post 14 avril 2020) : Amen
  social (deux dates à corriger dans openfisca-tunisia et dans les générateurs/figures/tableaux
  qui en dépendent), décret n° 2022-715, lois n° 2026-1/2026-2 (18 février → 14 février 2026,
  glossaire et volumes concernés), séries sources de `tunisia-data` à aligner. (hérité l. 6431-6436)
- [ ] Parcours et index par institution : restent les ministères, offices, banques publiques,
  le Trésor et l'arabe (`parcours-atmp.qmd` existe déjà dans les repères, le reste de
  l'extension n'est pas confirmé fait). (hérité l. 6459-6460)
- [ ] Références communes à plusieurs livres : unifier pagination/adresses arabes des neuf clés
  restantes (`references_tolerances.yml`) ; fusionner `loi2020-45-lfr` et `lfc-2020` après
  décision humaine ; clés orphelines en attente de lecture (`loi-76-63`, `loi-81-56`,
  `loi-82-67`, `loi92-81`, `decret-loi-85-14`). (hérité l. 6481-6491)
- [ ] Tableaux engendrés : règle générale (tout paramètre vient d'un générateur openfisca) non
  respectée pour Retraites et Prestations sociales, dérogation provisoire. (hérité l. 6496-6497)
- [ ] Traductions arabes : 88 fichiers en retard au 25 octobre 2026 (quatre ensembles jamais
  traduits : `annexe-pib.qmd`, `_regard_banque_mondiale.qmd`, Santé, Éducation et formation,
  Entreprises publiques) ; stratégie de découpage pour le gros chapitre des prestations encore à
  statuer. Pertinent seulement si les repères maintiennent une traduction arabe active en continu
  (sinon OUTILLAGE/obsolète, voir tableau). (hérité l. 6500-6520, 6559-6562)
- [ ] Budget de l'État voté 1986-2026 (série `jort-lf-budget-etat`) : aucun chapitre ni figure ne
  l'emploie encore dans le précis ; usages à instruire un par un (contexte longue période,
  écart loi initiale/complémentaire, fonds spéciaux) ; lacunes de fonds spéciaux 1986-1989,
  clés bibliographiques manquantes de onze lois complémentaires, fascicule français LF 2023
  absent du corpus. Vérifier si `annexe-budget-etat.qmd` des repères utilise déjà cette série.
  (hérité l. 6553-6562)

### Fiscalité, TVA et droits de consommation — points de lecture ouverts
- [ ] Droits de consommation (boissons alcoolisées) : coquille non tranchée entre l'édition
  française et arabe de la LF 2016 (vins mousseux classés, 4 D vs 24 D) ; décret d'application
  de l'art. 23 de la LF 2025 et arrêté conjoint de l'art. 55 de la LF 2026 non lus ; confrontation
  ligne à ligne du tableau consolidé 2023 aux LF 2024-2026 (fascicules français 2023/2024
  absents du corpus) ; tableaux des LF 2000-2004 à relire à l'image ; habilitation de l'art. 86
  de la LF 1989 (absence de la position 22-04) à vérifier sur le tarif de 1988, sans conclure ;
  date de l'avis aux embouteilleurs de 1997 inconnue ; date de dépôt du décret n° 93-2090 non
  lue ; arrêtés du 4 juin 1998 et du 14 décembre 2006 non lus ; recherche du motif « 97-1368 »
  sur les fascicules scannés 2016-2026 (fiche `r-modificatifs-decret-97-1368`) ; relecture arabe
  de trois termes du décret de 1997. (hérité l. 6632-6677)

### Lectures ponctuelles héritées des lots « À revérifier sur le poste » (18-23 novembre 2026)
Textes versés d'après les seules notices de `jort_cache.db`, non relus à l'image ; à confirmer
avant de les citer comme sourcés dans les repères :
- [ ] Currie et Gahvari (2008) : DOI non résolu depuis le cloud. (hérité l. 153)
- [ ] Lot 3 transport : intitulé français et pages du décret n° 2018-1006 (édition française à
  trouver), date du décret n° 70-46, objet des lois n° 79-9 et n° 88-139. (hérité l. 154)
- [ ] Lot 4 éducation : deux décrets EIT à relire (dates d'effet et montants), URL de l'arrêté de
  1957 contredite par le fichier local. (hérité l. 155)
- [ ] Lot 5 agriculture : date de publication du décret n° 70-104 et deux rectificatifs, objet
  des textes du ministère, numéros de décret vs JORT pour trois décrets de calamité, arrêté
  « sécheresse 2023-2024 » non trouvé dans la base. (hérité l. 156)
- [ ] Lot 6 prestations sociales : intitulé français des décrets gouvernementaux n° 2016-1401 et
  1402, URL pist.tn à corriger pour deux décrets-lois de 2020, objet de trois lignes de 2020.
  (hérité l. 157)
- [ ] Lot 7 marché du travail : deux clés non relues (FNE 2000, contrat de dignité 2017) ;
  arrêtés d'agrément des conventions, position UGTT, pages LF 2005/2010 encore au TODO du
  bibliographe. (hérité l. 158)
- [ ] Lot 8 compensation : prix et dates d'effet de quatre arrêtés de 1983-1984 non lus ; date
  d'effet de l'arrêté de 1989 sur l'huile de mélange ; nature exacte (modification ou refonte)
  des arrêtés de transport de 1957 ; fichiers locaux vs URL pist.tn divergents. (hérité l. 159)
- [ ] Lot 9 rémunérations publiques : décret n° 88-908 et son rectificatif non relus. (hérité l. 160)
- [ ] Lot 10 finances locales : six modificatifs du décret n° 98-1428 non relus, classement
  « ajustement » à confirmer. (hérité l. 161)
- [ ] Lot 11 retraites : `decret82-504` non relu. (hérité l. 162)

## À porter depuis le précis

Points pour lesquels le précis (`origin/master` du 29 novembre + 1 commit) est susceptible
d'avoir avancé au-delà de ce que montre `site/fr/` des repères (copié le 27 novembre) ; à
confirmer par diff des fichiers cités avant de porter.

- `precis/fr/fiscalite/_tva.qmd`, `_timbre_enregistrement.qmd` : les lectures et versements
  bibliographiques du 24 octobre au 1er novembre 2026 décrits lignes 182-235 (quatre clés
  Zotero, décret n° 97-1339, chapitre timbre/enregistrement complet) doivent être comparés au
  `_tva.qmd` et au `_timbre_enregistrement.qmd` des repères (absent de `site/fr/fiscalite/` à
  ce jour — à vérifier si le chapitre timbre existe sous un autre nom).
- `precis/fr/fiscalite/_impot_revenu.qmd` : les passages conservés du plan type (catégories de
  l'article 8, section « La longue période ») ne sont que partiellement repris dans
  `backlog-irpp.md` des repères, qui dit le chapitre « réduit au barème » — comparer avec la
  version précis à jour pour lister précisément ce qui manque encore (déjà partiellement suivi,
  voir tableau ci-dessous).
- `precis/docs/notes/annexe-budget-etat.md`, `annexe-budget-desagregation.md` : vérifier que les
  BROUILLON de `site/fr/annexe-budget-etat.qmd` correspondent bien à la dernière version de ces
  notes côté précis (le précis a pu avancer la désagrégation entre le 27 et le 29 novembre).
- Notes de compensation non commitées côté précis (`compensation-pb-depuis-1992-2026-11-18.md`,
  `compensation-produits-base-complements-2026-11-17.md`, dans des worktrees) : si elles ont été
  commitées sur `master` du précis depuis, à porter vers le volume Compensation des repères.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| PRs ouvertes #875, #871, #884, #812 (précis) | OUTILLAGE | PR GitHub du dépôt précis, sans objet pour les repères | l. 37 |
| Branches distantes sans PR (`chantier/agriculture-livre`, etc.) | OUTILLAGE | Branches git du précis, obsolètes après archivage | l. 38 |
| Job « Tests » unittest/pytest | OUTILLAGE | CI du précis ; repères n'ont qu'un workflow `pages.yml` | l. 44 |
| Liens arabes de l'index (`plan-thematique`, `vue-comptes`, `plan-comptes`) | OUTILLAGE | Pages-relais `scripts/arabe_cablage.py`, propres au précis | l. 43 |
| Étiquette arabe de `fig-bud-recettes` non relue | DEJA-SUIVI | Couvert par le point « relecture arabe » de l'annexe budget ci-dessus | l. 43 |
| Issues `question-comptable` #925-954 | DEJA-SUIVI | Transférées en tickets repères #15-#44 (`precis-tickets-transferes.tsv`) | l. 86-113 |
| Décision QC6 avec le comptable national | OUVERT (déjà inclus ci-dessus) | Fusionné au point « contact comptable national » | l. 112-113 |
| Partage de la valeur ajoutée | OBSOLETE | Explicitement rapatrié hors précis vers `~/projets/notes-tunisie`, sans objet pour les repères | l. 114-128 |
| « Allow auto-merge » (réglage GitHub) | OUTILLAGE | Infra du robot de traduction/fusion du précis, absente des repères | l. 134 |
| Protection de `master` (contrôles obligatoires) | OUTILLAGE | Idem, CI du précis | l. 135 |
| Secret `PAS_D_INFRA_MOTS` | OUTILLAGE | Script `check_pas_d_infra.py` absent des repères | l. 136 |
| Noms de contrôles PR #734-739 | OUTILLAGE | Workflows de rendu du précis (`rendre.yml`...) absents des repères | l. 139 |
| Loi n° 82-67 art. 16 (APIA) | FAIT-REPERES (via précis) | Vérifié le 20 novembre 2026, PR #828 fusionnée ; coché dans la source | l. 145 |
| Verme 2016 (clé bibliographique) | FAIT-REPERES (via précis) | Vérifié et renommé, PR #828 fusionnée ; coché dans la source | l. 146 |
| `_impot_societes.qmd`, `_impot_fortune.qmd` forme | FAIT-REPERES | Conformes au plan type d'après le tableau hérité lui-même | l. 6193-6195 |
| `retraites/_secteur_*.qmd` forme | FAIT-REPERES | Rangement par mécanisme jugé bon par le tableau hérité lui-même | l. 6198 |
| `_impot_revenu.qmd`, limites du plan type | DEJA-SUIVI | Diagnostic repris dans `backlog-irpp.md` des repères (chapitre réduit au barème) | l. 6203-6232 |
| Titres arabes et glossaire, issues #151, #77, #54, #53 | DEJA-SUIVI | Transférées en tickets repères #10, #9, #8, #7 | l. 6483-6484 |
| Garde-fou de troncature de traduction | OUTILLAGE | Corrigé côté outillage du précis (`translate_sync`), sans équivalent dans les repères | l. 6552-6557 |
| Zotero — poussées et descente (25/10, 2/11/2026) | OUTILLAGE | Process bibliographique propre au précis (Zotero, scripts `sync_biblio`) | l. 6497-6517 |
| Dix passages de l'archiviste (29 nov–4 nov 2026, sections « N-ième passage ») | FAIT-PRECIS (narration close) | Journal de clôtures de PR du précis ; presque tous les points y sont dits faits ou tranchés ; aucun report net vers les repères identifié hormis les lignes listées ailleurs dans ce fichier (décret n° 2009-2508, art. 4/9 loi n° 94-28, `check_copies_locales.py`) | l. 6578-6628 |
| Lecture séquentielle des textes déjà lisibles (plan en 5 points) | OUTILLAGE | Méthode de travail du documentaliste précis (OCR ciblé, chaîne éditoriale, priorités de lecture) | l. 6583-6606 |
| Correctif `_tva_tableaux.qmd` ligne 34 (art. 71 LF 2005) | FAIT-PRECIS-NON-PORTE (mineur) | Corrigé côté précis (PR #690) ; à vérifier si `_tva_tableaux.qmd` des repères porte encore l'erreur | l. 6627 |


# Backlog — volume « Entreprises publiques »

Relecture du 2026-12-04 : `relecture-entreprises-publiques/README.md` (tableau de bord et dossiers).

## Décision humaine (2026-12-04) : voie 2 — retravailler la forme d'abord
- [x] Choix entre publier en brouillon / retravailler / retirer : **retravailler d'abord la forme**
  des cinq grands chapitres (transports, offices, secteur financier, énergie, industrie) avant
  publication : scission au-delà de 25 000 mots, « En bref » en tête, ruptures au premier plan
  (ce qui allège aussi les pages). Les deux signaux 1 ci-dessous sont corrigés dans ce même chantier.
- [x] Plan du chantier de forme — **décidé le 2026-12-05** (programme-socle) :
  - **Restructuration conservatrice**, pas `ppg-scaffold` (fait pour les chapitres de dispositif, il
    réécrirait des chapitres existants, figures Python comprises) : aucun fait ajouté ni retiré ; on
    déplace, on replie ; seule la prose d'encadrement est neuve (« En bref » du chapitre, phrase-clé en
    tête de chaque entité, synthèse des ruptures du secteur). Contrôle par script
    (`scripts/conservation_chapitre.py`) : mêmes phrases, figures, citations, ancres `sec-ep-*` avant
    et après, redites retirées listées.
  - **Plan type d'un chapitre EP** (règle 16 adaptée) : En bref (entités, poids, ce que l'État verse et
    reçoit) → le secteur sur la longue période (3 à 6 ruptures) → une section par entité (phrase-clé,
    ruptures, deux familles de chiffres nommées : comptes de l'entreprise / fiches du ministère ;
    réserves des CAC et chronologies repliées) → ce que le secteur coûte et rapporte (renvois).
  - **Scission** : transports → ferroviaire et urbain (SNCFT, Transtu, RFR, métro de Sfax) / routier
    (Autoroutes, ATTT, SNTRI, SRT) / aérien et maritime (Tunisair, OACA, OMMP, CTN) ; offices →
    régulation agricole et commerce (OC, ONH, OTC, OTD, SOTUMAG) / monopoles et santé (RNTA, Régie des
    alcools, MTK, PCT) ; secteur financier → banques (STB, BH, BNA, BTE) / financement ciblé et
    assurance (BFPME, BTS, CPSCL, STAR, Tunis Re). Énergie et industrie : pas de scission.
  - **Ordre** : pilote industrie (gabarit seul), puis transports (scission), offices, secteur
    financier, énergie. Architecte et rédacteur Opus ; script, rendu, recette Sonnet ; coût par `ppg-tokens`.
  - **Source de vérité** : ce dépôt pour ce volume ; le volume du précis reste figé (l'humain a suivi les
    recommandations, 2026-12-05).
- [x] Le volume reste en ligne tel quel en attendant (2026-12-05).

### Avancement
- [x] **Pilote industrie (2026-12-05, non commité, en attente de relecture humaine)** : plan
  `docs/notes/entreprises_publiques-industrie-plan.md` (§ 6 = gabarit réutilisable), exemptions
  `docs/notes/entreprises_publiques-industrie-exemptions.yml`, chapitre restructuré. Conservation OK :
  408 → 447 phrases, 381 conservées, 27 retraits exemptés (redites des blocs « source », 2 renvois),
  66 phrases neuves (1 330 mots) ; 26/26 blocs de code intacts ; 0 ancre, clé, lien, commentaire perdu.
  Rendu du volume (13 min), recette OK, golden recapturé (seuls les titres d'industrie changent :
  renumérotation). Coût : architecte ~203 k jetons, rédacteur ~163 k (Opus). Correction du
  coordinateur : phrase « six des sept en perte » (fausse : CPG bénéficiaire en 2023) remplacée.
  - [ ] Relecture humaine du rendu (« En bref » dense ; blocs repliés imbriqués).
  - [ ] Question : totaux de secteur (dette, pertes, emploi) ? hors restructuration conservatrice
    (travail de documentaliste).
  - [ ] Question : ordre des entités (conservé ; ordre par poids défendable).
  - [ ] Constat : le poids de la page ne baisse pas (2,4 Mo) — il vient des 26 figures, pas de la
    prose ; le repli ne l'allège pas. Piste : figures en SVG externes (`svg_externe` du socle) ou
    chargement paresseux, à traiter à part.
  - [ ] Avertissements pandoc préexistants « Div unclosed » au rendu de `_garanties.qmd` et
    (probablement) `_energie.qmd` : clôtures `:::` à vérifier.
- [ ] Transports (scission en trois).
- [ ] Offices (scission en deux ; règle aussi le signal 1 « redondance »).
- [ ] Secteur financier (scission en deux).
- [ ] Énergie (signal 1 : figure de trajectoire ou retrait des cinq renvois).

## À corriger avant publication (signaux 1)
- [ ] Énergie : section « longue période » du renouvelable sans la figure de trajectoire annoncée,
  cinq renvois y mènent (TODO figures `fig-ep-enr-trajectoire`).
- [ ] Offices : redondance « Ce que la loi lui confie » / chronologie repliée, pour les neuf entités.

## Forme (signaux 2, tout le volume)
- [ ] Section « En bref » en tête de chaque chapitre (aucune aujourd'hui).
- [ ] Dinars constants (règle 9) — dépend de l'indice des prix.
- [ ] Scission des chapitres au-delà de 25 000 mots ; pages de 2,4 à 4,1 Mo (la recette du socle
  tolère 4500 ko pour la Tunisie, seuil à redescendre après scission).
- [ ] Nommer les deux familles de chiffres (comptes des entreprises / fiches du ministère).

## Vérifications restantes
- [ ] Second passage ciblé sur les **montants** tirés des rapports (STEG, ETAP, banques, ARRU) contre
  les PDF : seul moyen de mesurer le vrai taux d'erreur.
- [ ] Loi n° 2015-12 : pagination française (le fascicule JORT 2015 n° 38 rangé en `fr/` est en arabe).
- [ ] Décret n° 2016-1393 (compensation STIR) : montant à recouper sur le fascicule.
- [ ] Fascicules JORT 1993 n° 28 et n° 86 sans couche texte (garanties).
- [ ] Figdata non confrontées : ONAS, Ciments de Bizerte, Ciments d'Oum El Kélil, AFI, résultats des
  sociétés cotées.

## Reversé du backlog du socle (D20, 20/12/2026 ; source : socle-socio-fiscal/docs/notes/a-reverser-aux-guides-2026-12-20.md)

#### 1. « Div unclosed » au rendu FR (socle L. 699 du 20/12) — cible `docs/notes/backlog-entreprises-publiques.md`


- [ ] À reverser. **Doublon** : l'entrée existe déjà côté guide (l. 48 : « Avertissements pandoc préexistants
  « Div unclosed » au rendu de `_garanties.qmd` et (probablement) `_energie.qmd` »). Compléter celle-ci avec la
  localisation ci-dessous, sans créer d'entrée nouvelle. A4 : « à vérifier » (non tranché faute de rendu ; les
  journaux du banc `~/projets/public-policy-guides-banc/_logs/baseline` pourront trancher).

Texte complet (socle, inchangé) :

> - [ ] (2026-12-04 soir : localisé dans `/tmp/rendu_ep.log`, volume entreprises_publiques — `_recettes`, `_energie` (et `_garanties` selon son backlog) ; les `:::` des sources sont équilibrés (hors code), la cause est donc dans la sortie engendrée par les chunks ou dans le parsage pandoc → rendu `keep-md` à faire ; suivi dans `reperes-socio-fiscaux-tunisie/docs/notes/backlog-entreprises-publiques.md`, chantier programme-socle) Rendu FR Tunisie : avertissements Quarto « Div unclosed » / « ::: » dans un volume rendu le
>   2026-12-04 (vers `_cessions.qmd`, entreprises_publiques ?) — antérieur, à localiser.

## Sources des banques publiques dans tunisia-data (GUI-18, signalé par roadmap le 30/12)

Constat de GUI-18 (notes-tunisie!1, fusionnée). À corriger dans ~/projets/tunisia-data, par branche et PR ; sans urgence.
- [ ] `bh-bank/2017_consolide.pdf` : c'est toujours le fichier d'HexaByte (102 138 octets), pas les états de la BH.
  Remplacer par les états financiers consolidés 2017 de la BH (site de la BH, BVMT ou CMF), provenance et SHA256 à
  jour.
- [ ] `bh-bank/2007_consolide.pdf` : mal cadré, sans aucune mention de périmètre ni de consolidation. Remplacer par les
  vrais états consolidés 2007 de la BH (mêmes sources).
- [ ] STB 2020 : la note de périmètre de consolidation manque ; la p. 21 du consolidé ne donne que l'actionnariat.
  Chercher la note des états consolidés 2020 (rapport annuel complet, CMF).

# RFC 0001 — Le plan de l'ouvrage

- **Statut** : tranchée en partie (voir « Décision » ci-dessous).
- **Date** : 25/11/2026 ; portée du précis (PR #875, branche `rfc/plan-de-l-ouvrage`) le 05/12/2026.
- **Clôture** : date laissée à Mahdi.
- **Annexes engendrées** par `scripts/rfc_plans.py` sur `integration/option-d` du précis. **Elles
  ne sont pas portées** : elles décrivent l'état du précis au 25/11 et se lisent dans le dépôt archivé,
  branche `rfc/plan-de-l-ouvrage`. Les liens ci-dessous renvoient donc à l'archive :
  - [plan A, par les comptes](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/plan-a-comptes.md) ;
  - [plan B, thématique](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/plan-b-thematique.md) ;
  - [correspondance section par section](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/correspondance-plans.csv) ;
  - [opérations sans dispositif à raconter](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/operations-sans-dispositif.md), engendrée par `scripts/rfc_sans_dispositif.py`.

## Décision

- **Question 1, table des matières : plan A, par les comptes.** Le plan B sert seulement d'aide
  à la lecture. Pas de voie mixte (§ 6) : le plan B ne remplace pas la table des matières et ne
  déplace aucune section. *Correction du 28/12/2026 (Q270 b)* : la décision du 05/12 disait « le
  plan B n'est pas un second sommaire engendré », alors que la page « Le guide par thème » est
  engendrée par le socle depuis le manifeste. Elle est maintenue comme **vue** : les mêmes volumes,
  rangés autrement, sans changer leur domicile.
- **Vues du guide (Q270 b, 28/12/2026)** : un sélecteur, aussi sur l'accueil, offre les cinq vues
  qui existent : par les comptes (défaut), par thème, par opération (couverture), instruments,
  institutions et textes, index par institution. Les index par facette engendrés depuis un
  registre des sections (option b de `roadmap/docs/notes/gui16-vues-2026-12-28.md`) relèvent du
  socle.
- **Question 9, sommaire par situation de vie : non.** La proposition (PR #884 du précis,
  `sections-situations.csv`) reste lisible dans l'archive.
- **Questions encore ouvertes** : 2 à 8, 10 (devenue sans objet si le plan B n'est pas une table
  des matières) et 11 (opérations sans dispositif).
- La liste des déplacements vers le plan par opérations, mesurée sur le précis le 25/11/2026, est
  dans `docs/notes/plan-par-operations-mouvements.md`.

## 1. Objet et contexte

L'ouvrage documente, texte par texte, les politiques publiques de la Tunisie : impôts, cotisations, prestations, retraites, rémunérations, compensation, finances locales, et désormais les branches de la production. Il est bilingue, libre et en ligne. Il s'adresse à deux lecteurs :
- le citoyen ou le praticien, qui cherche un dispositif : « les retraites », « la TVA », « les allocations familiales » ;
- l'économiste, qui veut remonter de ce dispositif à son effet sur les grands agrégats.

L'ouvrage poursuit un but de long terme : pouvoir **reconstruire la comptabilité nationale** à partir des éléments qu'il décrit et documente. Chaque dispositif y est rattaché à une case des comptes : opération, secteur qui verse, secteur qui reçoit. Un encadré « Dans les comptes » compare le montant de l'ouvrage au chiffre de l'INS, et l'écart est publié. Un pilote existe pour les administrations publiques (le [compte reconstruit](../../precis/fr/compte-apu.qmd)), étendu aux autres secteurs ([les comptes des secteurs](../../precis/fr/compte-secteurs.qmd)).

Deux plans de l'ouvrage sont possibles :
- un **plan par les comptes** (A), qui suit la séquence des comptes nationaux ;
- un **plan thématique** (B), qui suit les questions du lecteur.

Les deux plans sont décrits en détail, jusqu'aux parties qui n'existent pas encore. **On demande aux relecteurs** de choisir le plan de la table des matières, de dire où ranger les cas difficiles et de désigner les parties manquantes prioritaires (questions numérotées au § 7). Aucun déplacement n'est fait tant que la RFC n'est pas close.

## 2. Plan A : par les comptes

Les parties sont les comptes de la séquence du SCN 2008 :
- production ;
- exploitation ;
- affectation des revenus primaires ;
- distribution secondaire ;
- redistribution en nature ;
- utilisation du revenu ;
- capital ;
- compte financier ;
- reste du monde ;
- équilibre des produits ;
- synthèse.

Les chapitres sont les opérations, avec leur code et leur libellé ; les sections sont les dispositifs. La somme des sections d'un chapitre donnerait l'opération, et la somme des chapitres le compte.

L'[annexe A](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/plan-a-comptes.md) détaille chaque chapitre :
- le montant 2023 de l'opération, tiré des comptes des secteurs de l'INS (éd. 2021-2025) ;
- sa part du compte ;
- son mode de reconstruction possible (loi, source administrative, méthode statistique, à déterminer) ;
- les postes du registre et les sections de l'ouvrage qui s'y rattachent, avec leur statut.

**Totaux, sur 52 chapitres d'opération et propositions** :

| Statut | Chapitres |
|---|--:|
| existe | 20 |
| ébauche | 3 |
| inexistant | 29 |

Parties qu'un ouvrage complet devrait avoir et qui n'existent pas, données comme propositions, sans contenu :
- le compte de redistribution en nature (D.63, publié par l'INS dans un tableau à part) ;
- l'équilibre des produits (TRE) ;
- les soldes et agrégats (B.5, B.6, B.7) ;
- les comptes de patrimoine non financiers (l'INS publie, en base 2015, des comptes de patrimoine financiers (encours 2014-2020 et flux 2015-2020, sans compte de réévaluation ni d'autres changements de volume), mais pas de patrimoine non financier) ;
- les comptes régionaux.

Un chapitre facultatif est proposé en tête de la partie « synthèse » : **« Conventions et imputations »**. Il réunirait les opérations qu'aucun dispositif ne raconte (§ 4), décrites par la méthode de l'INS plutôt que par un texte.

## 3. Plan B : thématique en sept parties

1. Le cadre.
2. La production.
3. L'emploi et les revenus.
4. Les prélèvements.
5. La protection sociale et les services publics.
6. La consommation, l'investissement et les échanges.
7. Les finances publiques et la vue d'ensemble.

Les volumes restent entiers, avec leurs chapitres. L'[annexe B](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/plan-b-thematique.md) donne chaque chapitre et son statut, ainsi que les volumes proposés qui n'existent pas.

**Totaux, sur 188 entrées** :

| Statut | Entrées |
|---|--:|
| existe | 128 |
| ébauche | 43 |
| à rédiger | 7 |
| inexistant (propositions) | 10 |

Les propositions de volumes inexistants sont : les services (commerce, tourisme, télécommunications), le secteur financier, les revenus des indépendants, les revenus du capital, le chômage (par renvoi), la pauvreté et les niveaux de vie, la monnaie et le crédit, le patrimoine public. Le budget de l'État, la dette et les comptes reconstruits existent déjà comme pages générales.

Six cas sont discutés :

| Volume | Options | Proposition |
|---|---|---|
| Rémunérations dans le secteur public | partie 3 (revenus du travail) ou partie 7 (finances publiques) | partie 3, avec un renvoi depuis la partie 7 |
| Compensation | partie 5 (protection sociale) ou partie 2 (prix administrés de l'énergie) | partie 5, avec des renvois depuis l'énergie |
| Caisses de sécurité sociale | partie 4 (avec les cotisations) ou partie 5 (avec les prestations) | partie 5 |
| Environnement | partie 2 ou partie 5 (services publics : assainissement, déchets) | partie 5 |
| Entreprises publiques | volume entier en partie 2 ; ou scindé : statut et relation financière avec l'État en partie 7, activité par branche en partie 2 | à scinder, plus tard (34 sections, 31 renvois) |
| Transport et services | partie 2, dans un ensemble « services » à créer | partie 2 |

## 4. Les opérations sans dispositif à raconter

Une partie des comptes ne correspond à aucune loi, aucune prestation ni aucune ligne du budget. Ces opérations relèvent de quatre familles ; l'[annexe](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/operations-sans-dispositif.md) donne pour chacune son code, ses montants 2020 et 2023, sa part du compte et une ligne sur la difficulté.

| Famille | Opérations | Ce qui les caractérise |
|---|---|---|
| Imputées | loyers imputés, SIFIM (P.119, D.41), consommation de capital fixe (P.51c), cotisations imputées (D.122, D.612), revenus attribués aux assurés (D.44), ajustement pour droits à pension (D.8) | aucune transaction observée : l'INS impute un montant par convention |
| Soldes et résidus | excédent d'exploitation et revenu mixte (B.2g, B.3g), variation de stocks (P.52), autres comptes à recevoir ou à payer (F.8), écart statistique | obtenus par différence |
| Fourre-tout | D.29, D.39, D.71, D.72, D.75, D.99 | rubriques « autres » ou « divers », à décomposer |
| Faible contenu | revenu disponible ajusté (B.7g), actifs non produits (NP), réévaluation et autres changements de volume, détail du compte financier (F.1 à F.7) | solde redondant, montant faible ou compte non publié |

Deux de ces opérations ne sont pas publiées par l'INS : les loyers imputés et l'ajustement D.8, absents de l'inventaire des tableaux des éditions en base 2015 (recherche citée dans l'annexe). La réévaluation et les autres changements de volume ne sont publiés pour aucun actif : le volume B de l'édition 2015-2020 donne les encours financiers (p. 28-41) et les flux (p. 14-25), d'où l'on ne tire que leur somme, par différence.

Ces opérations pèsent peu dans les comptes des sociétés non financières (7,4 % de leurs montants en 2023) et des ménages (9,2 %). Elles pèsent davantage dans ceux des administrations publiques (13,9 %) et surtout des sociétés financières (57,6 %), où le compte financier par instrument domine. La mesure est définie dans l'annexe.

## 5. Correspondance et coût

La [table de correspondance](https://github.com/benjello/precis-socio-fiscal-tunisie/blob/rfc/plan-de-l-ouvrage/docs/rfc/correspondance-plans.csv) donne, pour chacune des 979 sections existantes (volumes et pages générales), sa place dans le plan A et dans le plan B. Dans le plan A :
- 255 sections restent « à déterminer » ;
- 274 relèvent du cadre institutionnel, pages générales comprises.

| | Plan A | Plan B |
|---|--:|--:|
| Sections qui changent de volume | 314 | 0 (34 si l'on scinde les entreprises publiques) |
| Chapitres à scinder | 13 | 0 |
| Renvois touchés | 461 | 0 (31) |
| Fichiers arabes concernés | 42 | 0 |

Ce que chaque plan apporte, et à qui :
- **Plan A** : la somme des sections donne les comptes ; les cases vides se voient dans la table des matières elle-même. Il sert l'économiste et le comptable national, mais déroute le lecteur qui cherche un dispositif.
- **Plan B** : le lecteur trouve « les retraites » là où il les cherche, et presque rien ne bouge. Les comptes restent une couche de lecture : les encadrés « Dans les comptes » et les comptes reconstruits.

## 6. Voie mixte

Une voie mixte : un plan pour la table des matières, l'autre comme **sommaire engendré**. On peut aussi engendrer un troisième sommaire **par situation de vie** : famille, études, travail, chômage, maladie, retraite, pauvreté, logement.
- Le sommaire « par les comptes » s'engendre déjà depuis le registre des postes (`precis/fr/postes-comptables.csv`) ; il suffit d'y ajouter une ligne par section domicile.
- Le sommaire thématique demande une table `precis/fr/parties.yml` (volume → partie, ordre).
- Le sommaire par situation de vie demande une table `sections-situations.csv` (section → situations), saisie à la main.

Les encadrés « Dans les comptes » et les blocs de passage déjà en place valent pour les trois sommaires.

## 7. Questions aux relecteurs

1. **Table des matières** : (a) plan A, par les comptes ; (b) plan B, thématique ; (c) voie mixte : plan B pour la table des matières, plan A comme sommaire engendré ; (d) autre.
2. **Rémunérations publiques** : (a) emploi et revenus ; (b) finances publiques.
3. **Compensation** : (a) protection sociale ; (b) production (énergie).
4. **Caisses de sécurité sociale** : (a) prélèvements ; (b) protection sociale.
5. **Environnement** : (a) production ; (b) services publics.
6. **Entreprises publiques** : (a) volume entier ; (b) scindé entre statut (finances publiques) et activité (branches).
7. **Parties manquantes prioritaires** (trois au plus) : services ; secteur financier ; monnaie et crédit ; revenus des indépendants ; revenus du capital ; pauvreté et niveaux de vie ; redistribution en nature ; équilibre des produits ; comptes régionaux ; patrimoine.
8. **Niveau de détail comptable** dans les chapitres : (a) un encadré « Dans les comptes » par dispositif ; (b) en plus, un tableau « qui verse à qui » par chapitre ; (c) en plus, le passage chiffré du budget aux comptes.
9. **Sommaire par situation de vie** : (a) oui ; (b) non.
10. **Titres** : les titres des sept parties du plan B conviennent-ils ? Proposez-en d'autres le cas échéant.
11. **Opérations sans dispositif** (§ 4) : (a) un chapitre « Conventions et imputations » qui les réunit ; (b) chacune décrite dans le chapitre de son compte, sans chapitre propre ; (c) hors de l'ouvrage, dans l'annexe sur les comptes de la nation.

## 8. Comment répondre

On propose d'ouvrir **un fil de discussion par question** sur le dépôt, numéroté comme au § 7, et de clore à une date que fixera Mahdi. Rien n'est ouvert ni publié tant qu'il n'en a pas décidé le lieu. En attendant, les remarques se font en commentaire de la demande de fusion de cette RFC.

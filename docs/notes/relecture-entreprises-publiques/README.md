# Relecture du volume « Entreprises publiques » — tableau de bord (2026-12-04)

Objet : préparer la décision humaine sur le volume (brouillon du précis, français seul) : publier
avec la mention « brouillon », retravailler la forme, ou retirer le volume du site. Un dossier par
chapitre (23 dossiers ; le glossaire, engendré, n'est pas relu). Relecture faite par 10 agents
Sonnet en lecture seule, consolidée et corrigée par la session coordinatrice. Consigne :
`controles/consigne.md`. Coût mesuré par `ppg-tokens` : **13,78 $** pour les 10 agents (plus que les
« quelques dollars » prévus : 136 000 à 224 000 jetons par agent).

## Contrôles par script (`controles/`)

- **Fidélité au précis : 100 %** des mots, chapitre par chapitre (`fidelite.txt`) : la copie est
  identique au précis du 2026-12-02 ; relire l'une revient à relire l'autre.
- **TODO : 148** (138 documentaliste, 8 rédacteur, 2 figures) — tous en commentaires HTML, aucun
  visible dans le rendu (recette).
- **Clés de citation : 0 absente** sur tout le volume, aucune URL pist.tn hors forme (`cles.txt`).
  Les clés vivent surtout dans la bibliographie commune `site/fr/references.json`.
- **Recette** : aucun lien mort ni ancre orpheline dans le volume ; **5 pages dépassent le budget de
  poids** : secteur financier 4,1 Mo, transports 3,2 Mo, offices 2,6 Mo, énergie 2,5 Mo, industrie 2,4 Mo.
- **Forme** (`forme.json`) : **aucun chapitre n'a de section « En bref »** ; **aucun montant en
  dinars constants** (règle 9 — manque commun, lié à l'indice des prix) ; 5 chapitres de 22 000 à
  43 000 mots (au-delà du seuil de scission de 25 000 : transports, offices, secteur financier ;
  à la limite : énergie, industrie).
- **Cohérence entre chapitres** (`doublons.py`) : peu de redites (30 phrases de 15 mots ou plus
  communes à deux chapitres, surtout des formules d'avertissement) ; la loi n° 89-9 est citée dans 9 chapitres.

## Vérification des sources par échantillon

**143 affirmations vérifiées, 0 écart, 5 non vérifiables** (sources hors corpus local, pas de web).
**Portée réelle, à ne pas surestimer** : l'échantillon (environ 1 affirmation pour 2 000 mots, loin
des 10 % visés) porte surtout sur les **métadonnées des textes juridiques** (numéro, date, intitulé,
JORT, pages dans `jort_cache.db`), rarement sur le corps des fascicules, et très peu sur les
**montants tirés des rapports** (rapports annuels, commissaires aux comptes, fiches du ministère),
qui font l'essentiel du volume. À cela s'ajoutent quelques dizaines de chiffres du texte confrontés aux
figdata, sans écart. Conclusion prudente : pas d'erreur de référence juridique décelée ; la
justesse des montants issus des rapports reste **non mesurée**.

Corrections du coordinateur : plusieurs agents (secteur financier, habitat, cessions, recettes,
restructuration, emploi et comptes) signalaient des « clés absentes de `references.json` » : faux
positifs (ils n'avaient regardé que le fichier du volume), retirés et annotés dans les dossiers ;
les recommandations de cessions, recettes, restructuration et emploi-comptes, qui ne reposaient que
sur ce signal, passent de « retravailler » à « publier en brouillon ». Habitat : unité corrigée
(passifs de l'ARRU, 1 630 à 1 776 MD).

## Par chapitre

| Chapitre | Mots | TODO | Vérifiés | Écarts | Non vérif. | Signaux 1 | Recommandation |
|---|---:|---:|---:|---:|---:|---:|---|
| [annexe_couverture](annexe_couverture.md) | 1260 | 0 | 2 | 0 | 0 | 0 | publier brouillon |
| [annexe_liste](annexe_liste.md) | 5742 | 1 | 3 | 0 | 0 | 0 | publier brouillon |
| [annexe_registre](annexe_registre.md) | 720 | 1 | 3 | 0 | 0 | 0 | publier brouillon |
| [autres_entreprises](autres_entreprises.md) | 2820 | 3 | 5 | 0 | 0 | 0 | publier brouillon |
| [cessions](cessions.md) | 6792 | 2 | 9 | 0 | 0 | 0 | publier brouillon |
| [cotees](cotees.md) | 1944 | 1 | 5 | 0 | 1 | 0 | publier brouillon |
| [eau_communications](eau_communications.md) | 15755 | 10 | 7 | 0 | 0 | 2 | publier brouillon |
| [emploi_comptes](emploi_comptes.md) | 2185 | 2 | 3 | 0 | 0 | 0 | publier brouillon |
| [energie](energie.md) | 22893 | 18 | 9 | 0 | 0 | 2 | publier brouillon |
| [etudes](etudes.md) | 1260 | 1 | 3 | 0 | 0 | 0 | publier brouillon |
| [garanties](garanties.md) | 11448 | 4 | 8 | 0 | 2 | 0 | publier brouillon |
| [grandes_entreprises](grandes_entreprises.md) | 1972 | 0 | 6 | 0 | 0 | 0 | publier brouillon |
| [habitat](habitat.md) | 13942 | 11 | 6 | 0 | 0 | 1 | retravailler |
| [index](index.md) | 1704 | 0 | 3 | 0 | 0 | 0 | publier brouillon |
| [industrie](industrie.md) | 22805 | 16 | 10 | 0 | 0 | 2 | retravailler |
| [longue_periode](longue_periode.md) | 1500 | 1 | 3 | 0 | 0 | 0 | publier brouillon |
| [offices](offices.md) | 34664 | 20 | 8 | 0 | 0 | 3 | retravailler |
| [recettes](recettes.md) | 4628 | 3 | 12 | 0 | 0 | 0 | publier brouillon |
| [restructuration](restructuration.md) | 4269 | 5 | 6 | 0 | 0 | 0 | publier brouillon |
| [secteur_financier](secteur_financier.md) | 29202 | 18 | 10 | 0 | 0 | 1 | retravailler |
| [statut](statut.md) | 11219 | 1 | 9 | 0 | 2 | 0 | publier brouillon |
| [transferts](transferts.md) | 1712 | 2 | 4 | 0 | 0 | 0 | publier brouillon |
| [transports](transports.md) | 43046 | 30 | 9 | 0 | 0 | 0 | publier brouillon |
| **Total** | | | **143** | **0** | **5** | | |

Signaux 1 restants (à corriger avant publication, même en brouillon) :
- **énergie** : cinq renvois à la section « longue période » du renouvelable, qui n'a qu'une phrase et la
  chronologie repliée : la figure de trajectoire annoncée n'est pas versée (TODO figures) ;
- **offices** : redondance systématique entre « Ce que la loi lui confie » et la chronologie
  repliée qui suit, pour les neuf entités ; page trop lourde ;
- **eau et communications, habitat, industrie, secteur financier** : pas d'« En bref » (et pas de
  dinars constants) — constat de volume, signalé en 1 par ces agents, en 2 par les autres.

Signaux 2 récurrents : plan en catalogue (une entreprise après l'autre, même gabarit) sans
synthèse transversale ; comptes des entreprises et fiches du ministère mêlés sans les nommer comme
deux familles de chiffres (règle 10) ; réserves des commissaires aux comptes recopiées au dinar près
(dépouillement plus que prose) ; TODO très longs en commentaires.

## Lecture d'ensemble pour la décision

**Décision humaine du 2026-12-04 : voie 2 (retravailler d'abord la forme).** Suite : `../backlog-entreprises-publiques.md`.

Le volume est **factuellement sain sur ce que l'échantillon a pu mesurer** (références juridiques,
chiffres repris dans les figures) et **conforme à sa source**. Ses défauts sont de **forme** :
absence de vue d'ensemble par chapitre, longueur et gabarit répétitif des cinq grands chapitres,
pages trop lourdes, monnaie courante seule. Deux voies réalistes :
1. publier tel quel avec la mention « brouillon » (aucun signal factuel bloquant), en corrigeant
   les deux signaux 1 ponctuels (énergie, offices) ;
2. retravailler d'abord la forme des cinq grands chapitres (scission au-delà de 25 000 mots,
   « En bref » en tête, ruptures au premier plan), ce qui réduit aussi le poids des pages.

## Questions qui demandent le jugement humain (reprises des dossiers)

- Périmètre : les sociétés confisquées depuis 2011 sont-elles des entreprises publiques au sens de
  la loi n° 89-9 (cessions) ? Place du volume dans le site.
- Neutralité et présentation des réserves des commissaires aux comptes, de la dette et des garanties.
- Arbitrages entre éditions discordantes des fiches du ministère (habitat, recettes) et entre BCT et
  Cour des comptes (2011).
- Relecture par des spécialistes (voir `precis-socio-fiscal-tunisie/docs/portage-collectif.md`).

## Reports et lacunes de la relecture

- Montants des rapports (annuels, commissaires aux comptes, fiches du ministère) **non vérifiés
  contre les PDF** ; un second passage ciblé sur les montants (STEG, ETAP, banques, ARRU) mesurerait
  le vrai taux d'erreur.
- Énergie : pagination française de la loi n° 2015-12 non confirmée (le fascicule JORT 2015 n° 38
  rangé en `fr/` dans le corpus local est en arabe) ; compensation STIR 2016 (décret n° 2016-1393) non
  recoupée sur le fascicule.
- Garanties : fascicules JORT 1993 n° 28 et n° 86 sans couche texte (OCR exclue de la relecture) ;
  registre des plafonds 1958-2026 vérifié seulement par recoupement indirect.
- Figdata non confrontées : ONAS, Ciments de Bizerte, Ciments d'Oum El Kélil, AFI ; résultats des
  sociétés cotées ; emploi et comptes n'a pas de CSV de figure.
- Pourcentages de détention des sociétés cotées non vérifiables sans web.
- Annexes et index : échantillon limité à 2-3 affirmations par consigne.

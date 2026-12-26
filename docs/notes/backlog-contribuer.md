# Backlog — pilote « Contribuer » (décision Q41 = a de l'auteur, 26/12/2026)

Contexte : roadmap/docs/notes/contribuer-proposition.md, contribuer-inventaire.md. Le guide tunisien est
pilote du parcours « Contribuer » (juriste + relecture de traduction fr → ar).

## Fait (26/12)
- Socle monté à 5a32036 (contient core#172, 2ad2012) ; `ppg-issue-templates --force` avec URL, dépôt et JO
  explicites (sans eux, l'URL était déduite du nom du dossier ; vérifié le 26/12 : core 309713d le corrige déjà — `contribute.repo_name` lit le remote `origin`, repris par `ppg-issue-templates` (`tickets.py`) — rien à signaler) ; nouveau modèle
  `traduction.yml` (PR #96). Les modèles du pays (config, erratum, document, forme) sont remplacés par
  ceux du socle ; `question-comptable.yml` reste propre au pays. Perte mineure : « en français et en
  arabe » dans le lien de config.yml.
- Étiquette `pour-commencer` posée sur 5 tickets : #7, #8, #9 (validation d'un terme du glossaire arabe),
  #14 (table des déductions familiales sans « enfant non boursier du supérieur » ; chemins du ticket
  `precis/fr/...` périmés), #5 (statut de rémunération du personnel des caisses sociales, sur les textes).
- Ticket #97 (pour-commencer, traduction) : relire le texte arabe des formulaires (report de core).

## Chapitres arabes (état au 26/12, fichiers .qmd de site/fr comparés à site/ar)
252 fichiers fr ; 132 sans arabe ; 11 dont l'arabe est plus ancien que le français (dernier commit).
- **Volumes sans aucune traduction (112 fichiers)** : cadre (7), consommation (5), echanges (5),
  education (8), energie (10), entreprises_publiques (24), environnement (7), industrie (10), informel (6),
  investissement (4), logement (8), synthese (9), transport (9) ; racine : 20 sur 30 (annexes, « comment
  constitué »…). La chaîne de traduction automatique (`translation-sync.yml`, ticket #12) est suspendue
  (crédits épuisés, reprise estimée au 1/1/2027).
- **Arabe à mettre à jour** : compensation (4), racine (3), remunerations_publiques (2), agriculture (1),
  fiscalite (1).
- **Relecture prioritaire proposée** (arabe existant, issu de la traduction automatique, cœur du guide) :
  fiscalite (IRPP d'abord) → cotisations_sociales → retraites → prestations_sociales → caisses →
  finances_locales. Les termes du JORT arabe font foi (règle du terminologue).

## Reports
- [ ] Après la reprise de la traduction automatique : relancer l'inventaire (recompter manquants et retards).
- [ ] Socle : `ppg-issue-templates` (et `ppg-contributing`) déduisent l'URL du site du nom du dossier (faux
  dans un worktree : « tax-benefit.org/wt-tn ») : à signaler à core. URL retenue : https://tax-benefit.org/tunisia/
  (config.yml corrigé le 26/12, PR #98 ; github.io répond aussi). `--repo` attend le nom seul (« tunisia »).

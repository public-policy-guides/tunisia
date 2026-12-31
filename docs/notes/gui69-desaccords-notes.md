# Deux désaccords tranchés sur le texte

## 1. CNRPS 2006-2009 : le guide a raison ; l'ITCEQ omet la hausse de la LF 2002
Textes (corpus local JORT) :
- Loi n° 94-71 du 27/06/1994, art. unique, JORT n° 50 du 28/06/1994, p. 1086 (Jo05094.pdf) : affilié +1 pt dès 1er juil. 1994 (5→6 %), employeur +1,2 pt dès 1er juil. 1995 (7→8,2 %).
- LF 2002 (loi n° 2001-123 du 28/12/2001), art. 85, JORT n° 104 du 28/12/2001 (Jo1042001.pdf, pdf p. 12 ; texte chiffré, chiffres lus par OCR tesseract) : affilié +1 pt (0,50 au 1/7/2002, 0,25 aux 1/7/2003 et 2004) ; employeur +1,5 pt (0,50 au 1/7/2002, 0,25 aux 1/7 2003, 2004, 2005, 2006). Vise les art. 9 et 13 de la loi 85-12 et la loi 94-71.
- Loi n° 2007-43 du 25/06/2007, art. 1er, JORT n° 51 du 26/06/2007, p. 2198 (Jo0512007.pdf, pdf p. 6 ; texte propre) : employeur +1,8 pt (0,60 aux 1/1/2007, 2008, 2009) ; affilié +1,2 pt (0,40 aux 1/7/2007, 2008, 2009).
Calcul : employeur 8,2 + 1,5 = 9,7 % (juil. 2006), puis 10,3 / 10,9 / 11,5 % (2007-2009) = valeurs du guide. Affilié 6 + 1 = 7 % (juil. 2004), puis 7,4 / 7,8 / 8,2 %.
Explication de l'écart ITCEQ : 8,2 / 8,8 / 9,4 / 10,0 = base de 1995 (8,2) + seulement les paliers de 2007 (0,6 par an) ; la hausse de 1,5 pt de la LF 2002 est oubliée (écart constant de 1,5 ; côté affilié 6,0 / 6,4 / 6,8 / 7,2 : écart constant de 1,0 = hausse LF 2002). Ce n'est pas un problème de périmètre (retraite vs prévoyance) : les textes ne parlent que de la contribution au régime de pensions, et aucune autre composante n'y figure. Preuve interne : l'ITCEQ donne 12,5 en 2011 après 10,0 en 2009, alors que le décret-loi 2011-48 ajoute 1 pt (11,5→12,5) : 10,0+1 ≠ 12,5, donc la série ITCEQ est incohérente.
Conclusion : **le guide a raison** ; rien à corriger (dispositifs/cnrps.yml, étapes cnrps-2002 l. ~87-100 et cnrps-2007 l. ~108-122). À faire : mettre dans docs/notes/gui69-source-checks-notes.md (l. 10) « écart expliqué : l'ITCEQ omet la LF 2002 art. 85 ».

## 2. Barème IRPP 2025 : le guide a raison ; la Banque mondiale résume
Texte : loi n° 2024-48 du 9/12/2024 (LF 2025), art. 36-1, JORT n° 149 du 10/12/2024, p. 6429 (éd. arabe, Ja1492024.pdf, pdf p. 13 ; page confirmée : la ligne « صفحة 6429 » termine la page, art. 36 y figure). Art. 36-2 : revenus réalisés à partir du 1/1/2025.
Barème : 0 % jusqu'à 5 000 ; 15 % (5 000-10 000) ; 25 % (-20 000) ; 30 % (-30 000) ; 33 % (-40 000) ; 36 % (40 000-50 000) ; **38 % (50 000,001-70 000)** ; **40 % au-delà de 70 000** D. Taux effectifs maximaux de la tranche indiqués : 29,64 % à 70 000.
Explication : le barème antérieur plafonnait à 35 % au-delà de 50 000 D ; la Banque mondiale résume « 35→40 % » en omettant le palier intermédiaire de 38 % et en plaçant le seuil de 40 % à 50 000 au lieu de 70 000.
Conclusion : **le guide a raison** (38 % de 50 000 à 70 000, 40 % au-delà de 70 000). Vérifier seulement que le guide a aussi la tranche à 36 % (40-50 000) (irpp.yml « 2025 » l. 393-394 lu par le juriste) : voir ci-dessous.

## Reports / Lacunes
- Reports : relecture de l'art. 13 de la loi 85-12 (7 % employeur de base) non refaite ici (guide : vérifié, OCR) ; décret-loi 2011-48 non relu ici.
- Lacunes : aucune ; note : les chiffres de la LF 2002 viennent d'un OCR d'une seule page (cohérents avec les incréments et le total 9,7 du guide).

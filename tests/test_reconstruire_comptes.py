"""Pilote S13 : registre des postes et reconstruction du compte des administrations publiques."""
import csv
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

try:
    import yaml  # noqa: F401
    AVEC_YAML = True
except ImportError:
    AVEC_YAML = False


def lire(nom):
    with (RACINE / "site" / "fr" / nom).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


class TestRegistre(unittest.TestCase):
    def test_une_section_un_poste(self):
        p = lire("postes-comptables.csv")
        sections = [(x["volume"], x["chapitre"], x["ancre"]) for x in p]
        self.assertEqual(len(sections), len(set(sections)))
        self.assertEqual(len({x["poste"] for x in p}), len(p))

    def test_pas_de_montant_sans_serie(self):
        for x in lire("postes-comptables.csv"):
            if not x["serie"]:
                self.assertEqual(x["montant_reference"], "", x["poste"])


@unittest.skipUnless(AVEC_YAML, "PyYAML absent")
class TestReconstruction(unittest.TestCase):
    def test_verifier_sans_erreur(self):
        import reconstruire_comptes as rc
        self.assertEqual(rc.main(["--verifier"]), 0)

    def test_annee_reference_definitive(self):
        import reconstruire_comptes as rc
        an, ed = rc.annee_reference(rc.lire_csv(rc.CACHE / "cnat-secteurs.csv"))
        lignes = [l for l in rc.lire_csv(rc.CACHE / "cnat-secteurs.csv") if l["edition"] == ed and int(l["annee"]) == an]
        self.assertTrue(lignes and all(l["statut_annee"] == "definitif" for l in lignes))

    def test_montant_caisse_et_fenetre(self):
        import reconstruire_comptes as rc
        # forme « CAISSE|indicateur » : toutes les années de la série, édition la plus récente
        self.assertEqual(rc.montant("minfin-ep-caisses", "CNAM|recettes techniques", 2020), (3525.2, "2020-2023"))
        self.assertEqual(rc.montant("minfin-ep-caisses", "CNRPS|recettes techniques", 2022), (6197.6, "2020-2023"))
        # forme « CAISSE|indicateur|AAAA-AAAA » : rien hors de la fenêtre, années couvertes = la fenêtre
        self.assertEqual(rc.montant("minfin-ep-caisses", "CNSS|recettes techniques|2021-2023", 2020), (None, "2021-2023"))
        self.assertEqual(rc.montant("minfin-ep-caisses", "CNSS|recettes techniques|2021-2023", 2021), (3749.2, "2021-2023"))
        self.assertEqual(rc.montant("minfin-ep-caisses", "CNSS|recettes techniques|2021-2023", 2023), (4556.9, "2021-2023"))
        # forme sans caisse : indicateur seul, inchangée
        m, couv = rc.montant("minfin-ep-caisses", "recettes techniques", 2023)
        self.assertIsNotNone(m)
        self.assertEqual(couv, "2020-2023")

    def test_montant_somme_d_entreprises(self):
        import reconstruire_comptes as rc
        s = "entreprises-publiques-effectifs-par-entreprise"
        # « champ|e1;e2 » : somme sur ces entreprises, dernière édition de chaque exercice
        self.assertEqual(rc.montant(s, "charges_personnel_md|steg;etap", 2020), (619.0, "2018-2023"))
        # une entreprise sans valeur une année (Groupe chimique, 2023) : aucun montant, périmètre constant
        self.assertEqual(rc.montant(s, "charges_personnel_md|steg;gct", 2023), (None, "2018-2022"))
        # le poste du registre : 19 sociétés non financières, 2020
        p = next(x for x in lire("postes-comptables.csv") if x["poste"] == "remunerations-entreprises-publiques")
        self.assertEqual(rc.montant(p["serie"], p["colonne"], 2020), (2062.4, "2018-2023"))
        # source : les éditions lues, inscrites au registre, gardées si ce sont des sources de la série
        self.assertEqual(p["source"], "minfin-ep-2022;minfin-ep-2024;minfin-ep-2025")
        snap = {"s": {"sources": ["a", "b", "c"]}}
        self.assertEqual(rc.source_serie("s", snap, "b;c"), "b;c")
        self.assertEqual(rc.source_serie("s", snap, "b;x"), "a")
        self.assertEqual(rc.source_serie("s", snap, ""), "a")

    def test_fin_encadre_poste_borne(self):
        import reconstruire_comptes as rc
        borne = {"montant_reference": "", "colonne": "CNSS|recettes techniques|2021-2023", "annees": "2021-2023"}
        self.assertIn("chiffre les années 2021-2023, non l'année de référence 2020", rc.fin_encadre(borne, 2020, [2021, 2022, 2023]))
        sans = {"montant_reference": "", "colonne": "CNAM|recettes techniques", "annees": "2020-2023"}
        self.assertIn("ne chiffre pas encore", rc.fin_encadre(sans, 2020, []))
        # poste non borné sans valeur l'année de référence : ses années, suivies ou discontinues
        self.assertIn("chiffre les années 2022-2024, non l'année de référence 2020", rc.fin_encadre(sans, 2020, [2022, 2023, 2024]))
        self.assertIn("chiffre les années 2019, 2021 et 2023, non", rc.fin_encadre(sans, 2020, [2019, 2021, 2023]))
        self.assertIn("chiffre l'année 2023, non", rc.fin_encadre(sans, 2020, [2023]))
        self.assertEqual(rc.liste_annees([2008, 2009, 2010, 2022, 2023]), "2008-2010 et 2022-2023")
        # années lues dans la série, indicateur par indicateur : P.71 dès 1994 sauf 2022 (ni MBP5 ni MBP6), D.1
        # reçue en 2019-2024 seulement ; fenêtre d'un poste borné respectée
        p71 = {"serie": "bct-bdp-postes-s2", "colonne": "P.71 importations de biens"}
        self.assertEqual(rc.annees_chiffrees(p71), [y for y in range(1994, 2025) if y != 2022])
        self.assertEqual(rc.montant("bct-bdp-postes-s2", "D.1 rémunération reçue", 0)[1], "2019-2024")
        self.assertEqual(rc.annees_chiffrees({"serie": "bct-bdp-postes-s2", "colonne": "D.1 rémunération reçue"}),
                         list(range(2019, 2025)))
        self.assertEqual(rc.annees_chiffrees({"serie": "minfin-ep-caisses", "colonne": "CNSS|recettes techniques|2021-2023"}),
                         [2021, 2022, 2023])
        self.assertEqual(rc.annees_chiffrees({"serie": "", "colonne": ""}), [])
        avec = {"montant_reference": "3430.0", "colonne": "cotisations_md", "annees": "2000-2020"}
        self.assertIn("en chiffre 3 430,0", rc.fin_encadre(avec, 2020))

    def test_comparaison_selon_secteur(self):
        import reconstruire_comptes as rc
        from ppg_core.encadre_comptes import phrase
        cible = {("ressources", "autres_transferts_courants"): {"cible_ins_md": 4041.0}}
        qui = [{"operation": "autres_transferts_courants", "secteur": "reste du monde", "cote": "ressources",
                "niveau": "secteur", "valeur_md": 556.3}]
        rdm = {"secteur_verse": "snf;sf;menages", "secteur_recoit": "rdm", "cote": "ressources",
               "operation": "autres_transferts_courants", "montant_reference": "489.3", "colonne": "", "annees": ""}
        # poste sans administration : montant du reste du monde, jamais celui des administrations
        comp = rc.comparaison(rdm, cible, qui)
        txt = phrase(code_scn="D.7", libelle_operation="x", annee=2020, edition="e", flux=[], comparaison=comp,
                     montant_reference=489.3, unite_flux="en millions de dinars", unite="millions de dinars")
        self.assertIn("Le reste du monde y inscrit 556,3 millions de dinars (ressources)", txt)
        self.assertNotIn("administrations publiques", txt)
        # montant du secteur absent des comptes : pas de comparaison
        self.assertIsNone(rc.comparaison(rdm, cible, []))
        # plusieurs secteurs du côté du poste : pas de comparaison
        self.assertIsNone(rc.comparaison(dict(rdm, cote="emplois"), cible, qui))
        # poste d'une administration : montant de S13
        apu = dict(rdm, secteur_recoit="apu_centrale")
        self.assertEqual(rc.comparaison(apu, cible, qui).secteur, "apu")
        self.assertEqual(rc.comparaison(apu, cible, qui).montant, 4041.0)

    def test_residu_egal_cible_moins_postes(self):
        for l in lire("compte-apu-reconstruit.csv"):
            if l["somme_postes_md"]:
                self.assertAlmostEqual(float(l["residu_md"]), float(l["cible_ins_md"]) - float(l["somme_postes_md"]), places=1)


if __name__ == "__main__":
    unittest.main()


class TestEncadresArabes(unittest.TestCase):
    """Encadrés « في الحسابات » de l'édition arabe : un par poste, mêmes nombres que l'encadré français,
    aucun libellé français (hors balisage)."""

    def test_un_encadre_par_poste_memes_nombres(self):
        import re
        nombres = re.compile(r"\d[\d\u202f]*(?:,\d)?")
        for p in lire("postes-comptables.csv"):
            fr_ = (RACINE / "site" / "fr" / "encadres-comptes" / f"{p['poste']}.md").read_text(encoding="utf-8")
            ar = (RACINE / "site" / "ar" / "encadres-comptes" / f"{p['poste']}.md").read_text(encoding="utf-8")
            self.assertEqual(sorted(nombres.findall(fr_)), sorted(nombres.findall(ar)), p["poste"])
            sans_balises = re.sub(r"\{[^}]*\}|\([^)]*\.html[^)]*\)|\b[A-Z]\.\d+\w*", "", ar)
            self.assertNotRegex(sans_balises, r"[A-Za-zÀ-ÿ]{3,}", p["poste"])

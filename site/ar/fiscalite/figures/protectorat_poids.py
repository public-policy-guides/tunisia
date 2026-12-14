"""Poids de quelques impôts dans le budget de l'État tunisien sous le Protectorat (exercices 1891-1955-56).

Lit la série `protectorat-recettes-articles` (recettes réalisées par article, famille et sous-famille
d'impôt ; un exercice = un document : règlement définitif, annexe du rapport au Président de la République,
rapport d'activité, Statistique générale, Annuaire statistique). Les fonctions servent les paragraphes
« Le poids sous le Protectorat » des antécédents : droits de douane (`douane`), capitation et impôts sur le
revenu (`revenu`), monopoles (`monopoles`), taxe sur les transactions (`transactions`), impôts fonciers et
agricoles (`foncier`).

Aucun nombre en dur dans les textes : chaque valeur vient d'ici, calculée sur les montants lus.

Dénominateur commun : « recettes fiscales, monopoles compris » = somme, au titre I (ressources ordinaires),
des familles d'impôt (`FISCALES`). Les exercices où le document ne donne que des totaux de chapitre
(famille `agrege` : 1924, 1935) sont écartés. Les exercices où un document agrège une famille (sous-famille
`generique` ou `mixte` : SGT 1936-1937, Annuaire 1940-1946 pour 1939-1944) sont écartés des calculs qui
demandent le détail de cette famille.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[4] / "scripts"
sys.path.insert(0, str(_SCRIPTS))
import figtools  # noqa: E402

SERIE = "protectorat-recettes-articles"
FISCALES = ["personnelle_revenu", "fonciers_agricoles", "patentes", "timbre_enregistrement", "douane",
            "consommation", "transactions", "monopoles"]
# Hors du dénominateur : droits de ports, sanitaires et de navigation (rémunération de services, et les ports
# concédés n'entrent au budget qu'en 1913) ; retenues sur les remises des débitants (affectées à des caisses).
HORS_FISCAL = {("douane", "maritime"), ("monopoles", "retenues_debitants")}
# Droits de douane au sens strict : hors droits de ports, sanitaires et de navigation (`maritime`), produits
# accessoires (magasinage, plombage) et amendes.
DOUANE = ["importation", "exportation", "extraction", "statistique", "formalites_importation",
          "formalites_exportation", "generique"]
FORMALITES = ["formalites_importation", "formalites_exportation"]
# Impôts sur le revenu : contribution personnelle d'État et impôts cédulaires (hors patente).
REVENU = ["contribution_personnelle", "traitements_salaires", "valeurs_mobilieres", "benefices"]
# Produits des monopoles proprement dits (hors amendes et retenues sur les remises des débitants).
PRODUITS_MONOPOLES = ["tabacs", "sel", "allumettes", "poudres", "cartes", "the", "cafe", "generique"]


def _articles() -> pd.DataFrame:
    d = figtools.series(SERIE)
    d = d[d.titre.astype(str) == "I"].copy()
    d["exercice"] = d.exercice.astype(str)
    d["MF"] = d.montant_F / 1e6
    return d


def _ordre(ex) -> list[str]:
    return sorted(set(ex), key=lambda e: (int(str(e)[:4]), str(e)))


def _calendrier(d: pd.DataFrame) -> pd.Series:
    return d.groupby("exercice").calendrier.first()


def _tableau(d: pd.DataFrame, famille: str) -> pd.DataFrame:
    """Montants (MF) de la famille par sous-famille et par exercice, plus le total fiscal."""
    detaille = d.groupby("exercice").famille.apply(lambda f: not (f == "agrege").any())
    ex = [e for e in _ordre(d.exercice) if detaille.get(e, False)]
    hors = pd.Series(list(zip(d.famille, d.sous_famille)), index=d.index).isin(HORS_FISCAL)
    fisc = d[d.famille.isin(FISCALES) & ~hors].groupby("exercice").MF.sum().reindex(ex)
    t = (d[d.famille == famille].pivot_table(index="exercice", columns="sous_famille", values="MF",
                                             aggfunc="sum").reindex(ex).fillna(0.0))
    t["fiscal"] = fisc
    return t


def _ex(e: str, cal: pd.Series) -> str:
    """Libellé d'exercice, avec la durée quand elle est particulière."""
    c = cal.get(e)
    if c is None or pd.isna(c) or str(c) in ("", "nan"):
        return e
    return f"{e} ({str(c).replace(f'exercice {e} ', 'exercice ')})"


def _cols(t: pd.DataFrame, cols: list[str]) -> pd.Series:
    return t[[c for c in cols if c in t.columns]].sum(axis=1)


def douane() -> dict:
    """Droits de douane : part dans les recettes fiscales, monopoles compris ; sortie contre entrée au
    premier exercice ; taxe de formalités douanières rapportée aux droits d'importation."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "douane")
    t["douane"] = _cols(t, DOUANE)
    t["part"] = t.douane / t.fiscal * 100
    premier, dernier = t.index[0], t.index[-1]
    avant = [e for e in t.index if int(e[:4]) <= 1913]  # jusqu'à la Grande Guerre
    an_max = t.part.idxmax()
    f = t[_cols(t, FORMALITES) > 0].copy()
    f["formalites"] = _cols(f, FORMALITES)
    f["ratio"] = f.formalites / f.importation
    an_f = f.ratio.idxmax()
    return {
        "n": len(t), "premier": premier, "dernier": dernier,
        "part_premier": float(t.part.loc[premier]), "part_dernier": float(t.part.loc[dernier]),
        "part_max": float(t.part.max()), "an_max": _ex(an_max, cal),
        "fin_avant": avant[-1], "part_fin_avant": float(t.part.loc[avant[-1]]),
        "sortie_premier": float(t.exportation.loc[premier]),
        "entree_premier": float(t.importation.loc[premier]),
        "import_fin_avant": float(t.importation.loc[avant[-1]]),
        "douane_fin_avant": float(t.douane.loc[avant[-1]]),
        "formalites_premier": _ex(f.index[0], cal),
        "an_formalites": _ex(an_f, cal), "formalites": float(f.formalites.loc[an_f]),
        "import_formalites": float(f.importation.loc[an_f]), "ratio_formalites": float(f.ratio.max()),
        "formalites_dernier": float(f.formalites.loc[dernier]),
        "import_dernier": float(t.importation.loc[dernier]),
        "table": t,
    }


def revenu() -> dict:
    """Medjba (capitation) jusqu'en 1913, taxe personnelle ensuite ; impôts sur le revenu (contribution
    personnelle d'État et cédulaires) : premier exercice au budget et part au dernier exercice."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "personnelle_revenu")
    t["revenu"] = _cols(t, REVENU)
    med = t[t.medjba > 0]
    tp = t[t.get("taxe_personnelle", 0) > 0]
    # Exercices où la medjba est encore l'impôt de capitation (avant la taxe personnelle).
    capit = med[med.index.map(lambda e: e < tp.index[0])]
    part_med = capit.medjba / capit.fiscal * 100
    detail = t[(t.get("mixte", 0) == 0)]
    rev = detail[detail.revenu > 0]
    return {
        "med_premier": capit.index[0], "med_dernier": capit.index[-1],
        "med_min": float(capit.medjba.min()), "med_max": float(capit.medjba.max()),
        "part_med_premier": float(part_med.iloc[0]), "part_med_dernier": float(part_med.iloc[-1]),
        "tp_premier": tp.index[0], "tp_montant": float(tp.taxe_personnelle.iloc[0]),
        "med_reliquat": float(t.medjba.loc[tp.index[0]]),
        "tp_dernier": tp.index[-1],
        "vm_premier": t[t.get("valeurs_mobilieres", 0) > 0].index[0],
        "cpe_premier": t[t.get("contribution_personnelle", 0) > 0].index[0],
        "ts_premier": t[t.get("traitements_salaires", 0) > 0].index[0],
        "rev_dernier": _ex(rev.index[-1], cal), "revenu_dernier": float(rev.revenu.iloc[-1]),
        "part_rev_dernier": float(rev.revenu.iloc[-1] / rev.fiscal.iloc[-1] * 100),
        "patente_dernier": float(d[(d.exercice == rev.index[-1]) & (d.famille == "patentes")].MF.sum()),
        "table": t,
    }


def monopoles() -> dict:
    """Produits des monopoles : part dans les recettes fiscales et part du tabac, aux exercices où le
    document détaille les produits ; entrée du thé."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "monopoles")
    t["produits"] = _cols(t, PRODUITS_MONOPOLES)
    non_ventile = [e for e in t.index if t.get("generique", pd.Series(0.0, index=t.index)).loc[e] > t.produits.loc[e] / 2]
    # Détail par produit : écarter les exercices où le produit non ventilé fait plus de la moitié.
    t = t[t.get("generique", 0) <= t.produits / 2].copy()
    t["part"] = t.produits / t.fiscal * 100
    t["part_tabac"] = t.tabacs / t.produits * 100
    premier, dernier = t.index[0], t.index[-1]
    the = t[t.get("the", 0) > 0]
    return {
        "n": len(t), "premier": premier, "dernier": _ex(dernier, cal),
        "part_premier": float(t.part.loc[premier]), "part_dernier": float(t.part.loc[dernier]),
        "part_min": float(t.part.min()), "part_max": float(t.part.max()),
        "an_min": _ex(t.part.idxmin(), cal), "an_max": _ex(t.part.idxmax(), cal),
        "tabac_min": float(t.part_tabac.min()), "tabac_max": float(t.part_tabac.max()),
        "the_premier": the.index[0],
        "lacune": [e for e in non_ventile if e < the.index[0] and int(e[:4]) > 1900], "the_dernier": float(t.the.loc[dernier] / t.produits.loc[dernier] * 100),
        "tabac_dernier": float(t.part_tabac.loc[dernier]),
        "table": t,
    }


def transactions() -> dict:
    """Taxe sur les transactions (1948-) puis taxes à la production et à la consommation (1955-56) :
    montant et part dans les recettes fiscales, monopoles compris ; rang parmi les articles."""
    d = _articles()
    cal = _calendrier(d)
    t = _tableau(d, "transactions")
    t = t[t[[c for c in t.columns if c != "fiscal"]].sum(axis=1) > 0].copy()
    t["total"] = t.drop(columns="fiscal").sum(axis=1)
    t["part"] = t.total / t.fiscal * 100
    premier, dernier = t.index[0], t.index[-1]
    plein = t.index[1]  # premier exercice entier après l'institution
    # Rang de la taxe sur les transactions parmi les articles de l'exercice le plus récent.
    x = d[(d.exercice == dernier) & d.famille.isin(FISCALES)].sort_values("MF", ascending=False)
    tabac = float(x[x.sous_famille == "tabacs"].MF.sum())
    return {
        "premier": _ex(premier, cal), "plein": _ex(plein, cal), "dernier": _ex(dernier, cal),
        "montant_premier": float(t.total.loc[premier]), "montant_plein": float(t.total.loc[plein]),
        "part_plein": float(t.part.loc[plein]), "part_dernier": float(t.part.loc[dernier]),
        "tt_dernier": float(t.transactions.loc[dernier]),
        "production_dernier": float(t.get("production", pd.Series(0.0, index=t.index)).loc[dernier]),
        "consommation_dernier": float(t.get("consommation", pd.Series(0.0, index=t.index)).loc[dernier]),
        "premier_article": x.iloc[0].poste, "tabac_dernier": tabac,
        "table": t,
    }


def foncier() -> dict:
    """Impôts fonciers et agricoles (achour, canoun, dîme sur les oliviers, mradjas, khodors, puis taxes
    sur le bétail et la vigne, impôts sur les céréales et sur l'alfa) : part de la famille dans les recettes
    fiscales, monopoles compris, par période ; composition au premier exercice ; bornes des articles.

    Écarte les exercices où le document ne donne que la « propriété non bâtie » en un seul poste (SGT
    1936-1937, Annuaire 1940-1946 pour 1939-1944) : la composition n'y est pas lisible. Écarte aussi 1938,
    1945 et 1946, lus dans l'Annuaire 1947 (classement de 1947) : ce classement ne garde au chapitre I que
    les canouns et le bétail (15,9 MF en 1938, 80,1 en 1945) et reporte ailleurs le reste de la propriété non
    bâtie (22,8 et 90,0 MF à l'Annuaire 1940-1946 ; vigne, taxe de contrôle sur les céréales, mradjas, khodors),
    à total général égal (795,6 MF en 1938)."""
    d = _articles()
    cal = _calendrier(d)
    f = d[d.famille == "fonciers_agricoles"]
    agreges = set(f[(f.sous_famille == "mixte")
                    | f.poste.astype(str).str.startswith("Propriété non bâtie")
                    | f.source.astype(str).str.startswith("Annuaire statistique de la Tunisie 1947")].exercice)
    t = _tableau(d, "fonciers_agricoles")
    t = t[~t.index.isin(agreges)].copy()
    t["total"] = t.drop(columns="fiscal").sum(axis=1)
    t["part"] = t.total / t.fiscal * 100
    an = t.index.map(lambda e: int(e[:4]))
    premier, dernier = t.index[0], t.index[-1]
    avant = t[an <= 1913]  # jusqu'à la Grande Guerre
    fin_achour = int(t[t.achour > 0].index[-1][:4])
    entre = t[(an >= 1919) & (an <= fin_achour)]  # de la paix au dernier achour
    apres = t[an > fin_achour]

    def bornes(col):
        s = t[t.get(col, 0) > 0]
        return s.index[0], s.index[-1]

    ach = avant.achour
    alfa = t[t.get("alfa", 0) > 0]
    an_alfa = alfa.alfa.idxmax()
    cer = t[t.get("cereales", 0) > 0]
    an_cer = (cer.cereales / cer.total).idxmax()
    return {
        "premier": premier, "dernier": _ex(dernier, cal),
        "part_premier": float(t.part.loc[premier]), "total_premier": float(t.total.loc[premier]),
        "achour_premier": float(t.achour.loc[premier]), "canoun_premier": float(t.canoun.loc[premier]),
        "part_achour_premier": float(t.achour.loc[premier] / t.total.loc[premier] * 100),
        "part_canoun_premier": float(t.canoun.loc[premier] / t.total.loc[premier] * 100),
        "fin_avant": avant.index[-1], "part_fin_avant": float(avant.part.iloc[-1]),
        "achour_min": float(ach.min()), "an_achour_min": ach.idxmin(),
        "achour_max": float(ach.max()), "an_achour_max": ach.idxmax(),
        "entre_premier": entre.index[0], "entre_dernier": entre.index[-1],
        "entre_min": float(entre.part.min()), "entre_max": float(entre.part.max()),
        "apres_premier": apres.index[0],
        "apres_min": float(apres.part.min()), "apres_max": float(apres.part.max()),
        "part_dernier": float(t.part.loc[dernier]),
        "achour_bornes": bornes("achour"), "canoun_bornes": bornes("canoun"),
        "dime_bornes": bornes("dime_oliviers"), "khodors_bornes": bornes("khodors"),
        "betail_premier": bornes("betail")[0], "vignes_premier": bornes("vignes")[0],
        "cereales_premier": bornes("cereales")[0], "alfa_premier": _ex(alfa.index[0], cal),
        "an_alfa": _ex(an_alfa, cal), "alfa_max": float(alfa.alfa.max()),
        "part_alfa_famille": float(alfa.alfa.loc[an_alfa] / alfa.total.loc[an_alfa] * 100),
        "part_alfa_fiscal": float(alfa.alfa.loc[an_alfa] / alfa.fiscal.loc[an_alfa] * 100),
        "an_cereales": _ex(an_cer, cal), "cereales_max": float(cer.cereales.loc[an_cer]),
        "part_cereales_famille": float(cer.cereales.loc[an_cer] / cer.total.loc[an_cer] * 100),
        "djerba_premier": _ordre(f[f.poste.astype(str).str.contains("foncier spécial de Djerba")].exercice)[0],
        "vl_premier": _ordre(f[f.sous_famille == "valeur_locative"].exercice)[0],
        "vl_dernier": _ordre(f[f.sous_famille == "valeur_locative"].exercice)[-1],
        "ecartes": _ordre(agreges),
        "table": t,
    }


if __name__ == "__main__":
    for f in (douane, revenu, monopoles, transactions, foncier):
        r = f()
        print(f.__name__, {k: (round(v, 1) if isinstance(v, float) else v)
                           for k, v in r.items() if k != "table"})

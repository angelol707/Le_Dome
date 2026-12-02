import pandas as pd
import pytest

from src.q2.simulation import figure_impact, impact_hausse_prix, part_hors_domaine


def evenements():
    return pd.DataFrame({
        "prix_moyen_eur": [50.0, 100.0],
        "capacite": ["10000", "10000"],
        "billets_vendus": [5000.0, 5000.0],
    })


COEF = {"moyenne": -0.001, "plus_fort": -0.002, "plus_faible": 0.0}


def test_calcul_billets_a_la_main():
    res = impact_hausse_prix(evenements(), COEF).set_index("scenario")
    # hausses de 5 et 10 EUR -> -0.005 et -0.010 de remplissage -> -50 et -100 billets
    assert res.loc["effet moyen", "billets_par_evenement"] == pytest.approx(-75)
    assert res.loc["effet moyen", "variation_ventes_pct"] == pytest.approx(-1.5)
    assert res.loc["effet le plus fort", "billets_par_evenement"] == pytest.approx(-150)
    assert res.loc["effet le plus faible", "billets_par_evenement"] == pytest.approx(0)


def test_sans_hausse_aucun_effet():
    res = impact_hausse_prix(evenements(), COEF, hausse=0)
    assert (res["billets_par_evenement"] == 0).all()


def test_part_hors_domaine():
    # 100 EUR + 10 % = 110 EUR depasse le maximum observe (100 EUR)
    assert part_hors_domaine(evenements()) == pytest.approx(0.5)


def test_figure_impact(tmp_path):
    impact = impact_hausse_prix(evenements(), COEF)
    assert figure_impact(impact, tmp_path / "i.png").exists()

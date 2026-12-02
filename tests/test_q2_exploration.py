import numpy as np

from src.q2.exploration import (
    comparer_par_genre,
    figure_boite_prix,
    figure_prix_remplissage,
    figure_tranches,
    matrice_correlation,
    remplissage_par_tranche_prix,
    sept_nombres,
)


def test_sept_nombres(evenements_synthetiques):
    res = sept_nombres(evenements_synthetiques)
    assert list(res.index) == ["moyenne", "ecart_type", "min", "Q1", "mediane", "Q3", "max"]
    assert res["min"] <= res["Q1"] <= res["mediane"] <= res["Q3"] <= res["max"]


def test_tranches_remplissage_decroissant(evenements_synthetiques):
    res = remplissage_par_tranche_prix(evenements_synthetiques)
    assert len(res) == 4
    assert res["effectif"].sum() == len(evenements_synthetiques)
    # Dans la simulation, le prix fait baisser le remplissage
    assert res["remplissage_moyen"].iloc[0] > res["remplissage_moyen"].iloc[-1]


def test_comparer_par_genre(evenements_synthetiques):
    res = comparer_par_genre(evenements_synthetiques)
    assert set(res.index) == {"rap", "rock", "sport"}
    assert res["remplissage_moyen"].idxmax() == "sport"


def test_matrice_correlation(evenements_synthetiques):
    corr = matrice_correlation(evenements_synthetiques)
    assert np.allclose(np.diag(corr), 1)
    assert np.allclose(corr, corr.T)
    assert corr.loc["prix_moyen_eur", "taux_remplissage"] < 0


def test_figures(evenements_synthetiques, tmp_path):
    df = evenements_synthetiques
    assert figure_boite_prix(df, tmp_path / "b.png").exists()
    assert figure_prix_remplissage(df, tmp_path / "p.png").exists()
    tranches = remplissage_par_tranche_prix(df)
    assert figure_tranches(tranches, tmp_path / "t.png").exists()

import pytest

from src.q2.evaluation import (
    comparer_modeles,
    figure_coef_par_tour,
    figure_residus,
    resume_coef_prix,
    validation_croisee,
)
from src.q2.regression import VARIABLES_MULTIPLE, ajuster, construire_X
from tests.conftest import EFFET_PRIX_REEL


def test_validation_croisee_cinq_tours(evenements_synthetiques):
    tours = validation_croisee(evenements_synthetiques)
    assert list(tours["tour"]) == [1, 2, 3, 4, 5]
    assert tours["coef_prix"].mean() == pytest.approx(EFFET_PRIX_REEL, abs=5e-4)


def test_le_modele_bat_la_moyenne(evenements_synthetiques):
    res = comparer_modeles(evenements_synthetiques).set_index("modele")
    assert res.loc["avec_prix", "MAE"] < res.loc["moyenne", "MAE"]
    # Dans la simulation le prix compte : le retirer degrade l'erreur
    assert res.loc["avec_prix", "MAE"] < res.loc["sans_prix", "MAE"]


def test_resume_coef_prix(evenements_synthetiques):
    res = resume_coef_prix(validation_croisee(evenements_synthetiques))
    assert res["plus_fort"] <= res["moyenne"] <= res["plus_faible"]
    assert res["tours_negatifs"] == res["tours"] == 5


def test_figures(evenements_synthetiques, tmp_path):
    df = evenements_synthetiques
    tours = validation_croisee(df)
    assert figure_coef_par_tour(tours, tmp_path / "c.png").exists()
    modele, _ = ajuster(df, VARIABLES_MULTIPLE)
    X = construire_X(df, VARIABLES_MULTIPLE)
    assert figure_residus(modele, X, df["taux_remplissage"], tmp_path / "r.png").exists()

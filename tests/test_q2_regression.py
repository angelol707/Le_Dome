import pytest

from src.q2.regression import (
    VARIABLES_MULTIPLE,
    ajuster,
    coefficient_prix,
    comparer_avec_sans_complets,
    comparer_simple_multiple,
    construire_X,
)
from tests.conftest import EFFET_PRIX_REEL


def test_construire_X_encode_les_categories(evenements_synthetiques):
    X = construire_X(evenements_synthetiques, VARIABLES_MULTIPLE)
    assert "prix_moyen_eur" in X.columns
    assert "genre" not in X.columns
    assert any(c.startswith("genre_") for c in X.columns)


def test_modele_multiple_retrouve_effet_simule(evenements_synthetiques):
    modele, colonnes = ajuster(evenements_synthetiques, VARIABLES_MULTIPLE)
    assert coefficient_prix(modele, colonnes) == pytest.approx(EFFET_PRIX_REEL, abs=5e-4)


def test_comparer_simple_multiple(evenements_synthetiques):
    res = comparer_simple_multiple(evenements_synthetiques)
    assert list(res["modele"]) == ["simple", "multiple"]
    assert res.loc[1, "r2_apprentissage"] > res.loc[0, "r2_apprentissage"]


def test_comparer_avec_sans_complets(evenements_synthetiques):
    df = evenements_synthetiques.copy()
    df.loc[:9, "complet"] = True
    res = comparer_avec_sans_complets(df)
    assert list(res["echantillon"]) == ["tous", "sans_complets"]
    assert res.loc[1, "n"] == len(df) - 10

import numpy as np
import pandas as pd

from src.q2.donnees import (
    COLONNES,
    exclure_complets,
    preparer_donnees,
)


def evenements_test():
    return pd.DataFrame({
        "evenement_id": ["E1", "E2", "E3", "E4"],
        "genre": ["rap", "rock", "sport", "rap"],
        "jour_semaine": ["lun", "sam", "ven", "dim"],
        "capacite": [6500, 9800, 15800, 6500],
        "prix_moyen_eur": [50.0, 70.0, 40.0, 60.0],
        "notoriete_artiste": [30.0, np.nan, 50.0, 80.0],
        "billets_vendus": [3000.0, 5000.0, np.nan, 6500.0],
        "taux_remplissage": [3000 / 6500, 5000 / 9800, np.nan, 1.0],
    })


def test_preparer_supprime_lignes_incompletes():
    data = preparer_donnees(evenements_test())
    assert list(data["evenement_id"]) == ["E1", "E4"]


def test_preparer_garde_colonnes_et_ajoute_complet():
    data = preparer_donnees(evenements_test())
    assert set(COLONNES) <= set(data.columns)
    assert list(data["complet"]) == [False, True]


def test_capacite_traitee_comme_categorie():
    data = preparer_donnees(evenements_test())
    assert data["capacite"].dtype == object


def test_exclure_complets():
    data = exclure_complets(preparer_donnees(evenements_test()))
    assert list(data["evenement_id"]) == ["E1"]

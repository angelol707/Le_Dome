import matplotlib

# Backend sans fenetre pour generer les figures pendant les tests
matplotlib.use("Agg")

import numpy as np
import pandas as pd
import pytest

# Effet du prix connu a l'avance : -0,2 point de remplissage par euro
EFFET_PRIX_REEL = -0.002


@pytest.fixture
def evenements_synthetiques():
    """Jeu simule ou l'effet du prix est connu (EFFET_PRIX_REEL)."""
    rng = np.random.default_rng(0)
    n = 200
    genre = rng.choice(["rap", "rock", "sport"], n)
    capacite = rng.choice(["6500", "9800", "15800"], n)
    prix = rng.uniform(20, 130, n)
    notoriete = rng.uniform(0, 100, n)
    remplissage = (
        0.5
        + EFFET_PRIX_REEL * (prix - 70)
        + 0.004 * (notoriete - 50)
        + np.where(genre == "sport", 0.1, 0.0)
        + rng.normal(0, 0.03, n)
    )
    remplissage = np.clip(remplissage, 0.05, 1.0)
    cap = capacite.astype(int)
    return pd.DataFrame({
        "evenement_id": [f"E{i}" for i in range(n)],
        "genre": genre.astype(object),
        "jour_semaine": rng.choice(["ven", "sam"], n).astype(object),
        "capacite": capacite.astype(object),
        "prix_moyen_eur": prix,
        "notoriete_artiste": notoriete,
        "billets_vendus": remplissage * cap,
        "taux_remplissage": remplissage,
        "complet": remplissage >= 0.98,
    })

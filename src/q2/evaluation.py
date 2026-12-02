"""Evaluation du modele et stabilite de l'effet du prix.

Cours Evaluer un modele : MAE, RMSE, R2 (p. 25), validation croisee et
ecart entre les tours (p. 27-28). Cours Regression lineaire : comparer
au modele "moyenne" (p. 11), lire les residus (p. 18).
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold

from src.q2.regression import CIBLE, VARIABLES_MULTIPLE, construire_X


def _scores(y_vrai, y_pred):
    return {
        "MAE": mean_absolute_error(y_vrai, y_pred),
        "RMSE": mean_squared_error(y_vrai, y_pred) ** 0.5,
        "R2": r2_score(y_vrai, y_pred),
    }


def validation_croisee(df, variables=VARIABLES_MULTIPLE, k=5, graine=42):
    """Un tour par paquet : coefficient du prix et erreurs sur le paquet test.

    Le modele est ajuste sur 4/5 des evenements et juge sur le 1/5 restant.
    """
    X = construire_X(df, variables)
    y = df[CIBLE]
    lignes = []
    decoupage = KFold(n_splits=k, shuffle=True, random_state=graine)
    for tour, (app, test) in enumerate(decoupage.split(X), start=1):
        modele = LinearRegression().fit(X.iloc[app], y.iloc[app])
        ligne = {"tour": tour, **_scores(y.iloc[test], modele.predict(X.iloc[test]))}
        if "prix_moyen_eur" in X.columns:
            ligne["coef_prix"] = float(
                modele.coef_[list(X.columns).index("prix_moyen_eur")]
            )
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def validation_croisee_moyenne(df, k=5, graine=42):
    """Modele de reference : predire le remplissage moyen d'apprentissage."""
    y = df[CIBLE]
    lignes = []
    decoupage = KFold(n_splits=k, shuffle=True, random_state=graine)
    for tour, (app, test) in enumerate(decoupage.split(y), start=1):
        prediction = np.full(len(test), y.iloc[app].mean())
        lignes.append({"tour": tour, **_scores(y.iloc[test], prediction)})
    return pd.DataFrame(lignes)


def comparer_modeles(df, k=5, graine=42):
    """MAE, RMSE, R2 moyens (et ecart-type) : avec prix, sans prix, moyenne.

    Si retirer le prix ne degrade pas l'erreur, le prix n'apporte
    presque rien a la prevision des ventes.
    """
    sans_prix = [v for v in VARIABLES_MULTIPLE if v != "prix_moyen_eur"]
    resultats = {
        "avec_prix": validation_croisee(df, VARIABLES_MULTIPLE, k, graine),
        "sans_prix": validation_croisee(df, sans_prix, k, graine),
        "moyenne": validation_croisee_moyenne(df, k, graine),
    }
    lignes = []
    for nom, tours in resultats.items():
        ligne = {"modele": nom}
        for m in ["MAE", "RMSE", "R2"]:
            ligne[m] = tours[m].mean()
            ligne[m + "_ecart_type"] = tours[m].std()
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def resume_coef_prix(tours):
    """Coefficient du prix : moyenne, ecart-type, plus faible et plus fort."""
    c = tours["coef_prix"]
    return {
        "moyenne": float(c.mean()),
        "ecart_type": float(c.std()),
        "plus_faible": float(c.max()),   # le moins negatif
        "plus_fort": float(c.min()),     # le plus negatif
        "tours_negatifs": int((c < 0).sum()),
        "tours": int(len(c)),
    }


def figure_coef_par_tour(tours, chemin):
    """Barres : coefficient du prix a chaque tour de validation croisee."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(tours["tour"].astype(str), tours["coef_prix"] * 100, color="#4472c4")
    ax.axhline(0, color="black")
    ax.set_xlabel("Tour de validation croisee")
    ax.set_ylabel("Points de remplissage pour +1 EUR")
    ax.set_title("Effet du prix sur le remplissage, tour par tour")
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin


def figure_residus(modele, X, y, chemin):
    """Residus en fonction du remplissage predit (cours Regression p. 18)."""
    prediction = modele.predict(X)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(prediction, y - prediction, alpha=0.7)
    ax.axhline(0, linestyle="--", color="black")
    ax.set_xlabel("Remplissage predit")
    ax.set_ylabel("Residu (reel - predit)")
    ax.set_title("Residus du modele multiple")
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin

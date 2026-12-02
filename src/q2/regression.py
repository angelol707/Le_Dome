"""Regressions lineaires du remplissage sur le prix.

Cours Regression lineaire : LinearRegression (p. 9), lecture des
coefficients (p. 10), plusieurs variables (p. 19), un seul point peut
deplacer la droite (p. 16).
"""
import pandas as pd
from sklearn.linear_model import LinearRegression

from src.q2.donnees import exclure_complets

CIBLE = "taux_remplissage"
CATEGORIELLES = ["capacite", "genre"]

# Modele simple : le prix seul
VARIABLES_SIMPLE = ["prix_moyen_eur"]

# Modele multiple : on ajoute ce qui influence aussi le remplissage
VARIABLES_MULTIPLE = ["prix_moyen_eur", "notoriete_artiste", "capacite", "genre"]


def construire_X(df, variables):
    """Variables explicatives, categories transformees en colonnes 0/1."""
    categories = [v for v in variables if v in CATEGORIELLES]
    return pd.get_dummies(
        df[variables], columns=categories, drop_first=True
    ).astype(float)


def ajuster(df, variables):
    """Ajuste une regression lineaire ; renvoie le modele et les colonnes."""
    X = construire_X(df, variables)
    modele = LinearRegression().fit(X, df[CIBLE])
    return modele, list(X.columns)


def coefficient_prix(modele, colonnes):
    """Variation du remplissage pour +1 EUR de prix moyen."""
    return float(modele.coef_[colonnes.index("prix_moyen_eur")])


def comparer_simple_multiple(df):
    """Coefficient du prix seul, puis en presence des autres variables.

    Un coefficient n'a de sens qu'en presence des autres variables
    du modele (cours Regression p. 19).
    """
    lignes = []
    for nom, variables in [("simple", VARIABLES_SIMPLE), ("multiple", VARIABLES_MULTIPLE)]:
        modele, colonnes = ajuster(df, variables)
        X = construire_X(df, variables)
        lignes.append({
            "modele": nom,
            "coef_prix": coefficient_prix(modele, colonnes),
            "r2_apprentissage": float(modele.score(X, df[CIBLE])),
        })
    return pd.DataFrame(lignes)


def comparer_avec_sans_complets(df, variables=VARIABLES_MULTIPLE):
    """Coefficient du prix avec et sans les evenements complets.

    Un evenement complet plafonne la demande a la capacite : quelques
    points peuvent deplacer la droite (cours Regression p. 16).
    """
    lignes = []
    for nom, donnees in [("tous", df), ("sans_complets", exclure_complets(df))]:
        modele, colonnes = ajuster(donnees, variables)
        lignes.append({
            "echantillon": nom,
            "n": len(donnees),
            "coef_prix": coefficient_prix(modele, colonnes),
        })
    return pd.DataFrame(lignes)

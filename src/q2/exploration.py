"""Analyse exploratoire du lien prix / remplissage.

Cours Analyse exploratoire : sept nombres (p. 8), boite a moustaches (p. 10),
comparer selon la cible (p. 12), taux par tranche (p. 13),
matrice de correlation (p. 15-16).
"""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

NUMERIQUES = ["prix_moyen_eur", "notoriete_artiste", "taux_remplissage"]


def sept_nombres(df, colonne="prix_moyen_eur"):
    """Moyenne, ecart-type, min, Q1, mediane, Q3, max d'une colonne."""
    d = df[colonne].describe()
    return pd.Series({
        "moyenne": d["mean"],
        "ecart_type": d["std"],
        "min": d["min"],
        "Q1": d["25%"],
        "mediane": d["50%"],
        "Q3": d["75%"],
        "max": d["max"],
    }, name=colonne)


def remplissage_par_tranche_prix(df, n_tranches=4):
    """Remplissage moyen par tranche de prix (quartiles du prix)."""
    tranches = pd.qcut(df["prix_moyen_eur"], q=n_tranches)
    return (
        df.groupby(tranches, observed=True)
        .agg(
            effectif=("taux_remplissage", "size"),
            prix_moyen=("prix_moyen_eur", "mean"),
            remplissage_moyen=("taux_remplissage", "mean"),
        )
    )


def comparer_par_genre(df):
    """Prix et remplissage moyens par genre.

    Un genre a la fois moins cher et mieux rempli (le sport) fausse
    la lecture du prix seul.
    """
    return (
        df.groupby("genre")
        .agg(
            effectif=("prix_moyen_eur", "size"),
            prix_moyen=("prix_moyen_eur", "mean"),
            remplissage_moyen=("taux_remplissage", "mean"),
        )
        .sort_values("prix_moyen")
    )


def matrice_correlation(df, colonnes=NUMERIQUES):
    """Correlations de Pearson entre les colonnes numeriques."""
    return df[colonnes].corr()


def figure_boite_prix(df, chemin):
    """Boite a moustaches du prix moyen."""
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.boxplot(df["prix_moyen_eur"], orientation="horizontal", widths=0.6)
    ax.set_xlabel("Prix moyen du billet (EUR)")
    ax.set_yticks([])
    ax.set_title("Distribution du prix moyen par evenement")
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin


def figure_prix_remplissage(df, chemin):
    """Nuage prix / remplissage colore par genre, avec la droite globale."""
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df, x="prix_moyen_eur", y="taux_remplissage", hue="genre", ax=ax
    )
    sns.regplot(
        data=df, x="prix_moyen_eur", y="taux_remplissage",
        scatter=False, ci=None, color="black", ax=ax, label="Droite globale",
    )
    ax.set_xlabel("Prix moyen du billet (EUR)")
    ax.set_ylabel("Taux de remplissage")
    ax.set_title("Prix et remplissage des evenements")
    ax.legend()
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin


def figure_tranches(tranches, chemin):
    """Barres : remplissage moyen par tranche de prix."""
    fig, ax = plt.subplots(figsize=(9, 5))
    etiquettes = [f"{t.left:.0f}-{t.right:.0f} EUR" for t in tranches.index]
    barres = ax.bar(etiquettes, tranches["remplissage_moyen"] * 100)
    for barre, n in zip(barres, tranches["effectif"]):
        ax.annotate(
            f"n={n}",
            (barre.get_x() + barre.get_width() / 2, barre.get_height()),
            ha="center", va="bottom",
        )
    ax.set_ylabel("Remplissage moyen (%)")
    ax.set_title("Remplissage moyen par tranche de prix")
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin

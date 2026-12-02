"""Traduction d'une hausse de prix en billets vendus.

Cours Regression lineaire : lire le coefficient en langage metier (p. 10)
et rester dans le domaine ou le modele a appris.
"""
import matplotlib.pyplot as plt
import pandas as pd

SCENARIOS = [
    ("effet le plus faible", "plus_faible"),
    ("effet moyen", "moyenne"),
    ("effet le plus fort", "plus_fort"),
]


def impact_hausse_prix(df, coef, hausse=0.10):
    """Billets perdus par evenement pour une hausse de prix donnee.

    Pour chaque evenement : hausse en EUR x coefficient = variation de
    remplissage, x capacite = variation de billets. Les trois scenarios
    reprennent les coefficients obtenus pendant la validation croisee.
    """
    hausse_eur = df["prix_moyen_eur"] * hausse
    capacite = df["capacite"].astype(float)
    ventes = df["billets_vendus"].sum()

    lignes = []
    for scenario, cle in SCENARIOS:
        variation = (hausse_eur * coef[cle] * capacite).sum()
        lignes.append({
            "scenario": scenario,
            "hausse_prix_eur_moyenne": float(hausse_eur.mean()),
            "billets_par_evenement": float(variation / len(df)),
            "variation_ventes_pct": float(variation / ventes * 100),
        })
    return pd.DataFrame(lignes)


def part_hors_domaine(df, hausse=0.10):
    """Part des evenements dont le nouveau prix depasse le prix maximal observe."""
    nouveau = df["prix_moyen_eur"] * (1 + hausse)
    return float((nouveau > df["prix_moyen_eur"].max()).mean())


def figure_impact(impact, chemin):
    """Barres : variation de billets par evenement selon le scenario."""
    fig, ax = plt.subplots(figsize=(8, 5))
    barres = ax.bar(
        impact["scenario"], impact["billets_par_evenement"], color="#c0504d"
    )
    for barre, pct in zip(barres, impact["variation_ventes_pct"]):
        ax.annotate(
            f"{pct:.1f} %",
            (barre.get_x() + barre.get_width() / 2, barre.get_height()),
            ha="center", va="top", xytext=(0, -4), textcoords="offset points",
        )
    ax.axhline(0, color="black")
    ax.set_ylabel("Billets par evenement")
    ax.set_title("Effet estime d'une hausse de 10 % du prix")
    fig.tight_layout()
    fig.savefig(chemin, dpi=200)
    plt.close(fig)
    return chemin

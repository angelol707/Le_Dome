"""Etape 1 : chargement et preparation des donnees evenements pour la Q2."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CHEMIN_EVENEMENTS = ROOT / "data" / "processed" / "evenements_clean.csv"

COLONNES = [
    "evenement_id",
    "genre",
    "jour_semaine",
    "capacite",
    "prix_moyen_eur",
    "notoriete_artiste",
    "billets_vendus",
    "taux_remplissage",
]

# Au-dela de ce seuil, l'evenement est considere comme complet :
# la demande reelle est plafonnee par la capacite de la salle.
SEUIL_COMPLET = 0.98


def charger_evenements(chemin=CHEMIN_EVENEMENTS):
    """Lit le fichier evenements nettoye."""
    return pd.read_csv(chemin)


def preparer_donnees(df):
    """Garde les evenements exploitables pour l'analyse du prix.

    - supprime les lignes sans ventes ou sans notoriete ;
    - traite la capacite et le genre comme des categories
      (3 tailles de salle seulement) ;
    - ajoute un indicateur ``complet``.
    """
    data = df[COLONNES].dropna(
        subset=["billets_vendus", "notoriete_artiste", "prix_moyen_eur"]
    ).copy()

    data = data[data["prix_moyen_eur"] > 0]

    for col in ["genre", "jour_semaine", "capacite"]:
        data[col] = data[col].astype(str).astype(object)

    data["complet"] = data["taux_remplissage"] >= SEUIL_COMPLET

    return data.reset_index(drop=True)


def exclure_complets(df):
    """Retire les evenements complets (demande censuree par la capacite)."""
    return df[~df["complet"]].reset_index(drop=True)

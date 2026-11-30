from pathlib import Path

import pandas as pd

# Localisation des fichiers de données
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "raw"

# Chargement des données
evenements = pd.read_csv(DATA_DIR / "Dome_evenements.csv")
billets = pd.read_csv(DATA_DIR / "Dome_billets.csv")


def audit_dataframe(df, nom):
    print("\n" + "=" * 60)
    print(f"AUDIT : {nom}")
    print("=" * 60)

    print("\nDimensions :")
    print(df.shape)

    print("\nPremières observations :")
    print(df.head())

    print("\nTypes des variables :")
    print(df.dtypes)

    print("\nValeurs manquantes :")
    print(df.isna().sum())

    print("\nDoublons exacts :")
    print(df.duplicated().sum())

    print("\nStatistiques descriptives :")
    print(df.describe(include="all").T)

    print("\nNombre de valeurs distinctes :")
    print(df.nunique())


audit_dataframe(evenements, "Événements")
audit_dataframe(billets, "Billets")

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"


def nettoyer_evenements(df):
    df = df.drop_duplicates().copy()

    # Conversion de la date
    df["date"] = pd.to_datetime(
        df["date"], format="%Y-%m-%d", errors="raise"
    )

    # Conservation du jour initial
    df["jour_semaine_original"] = df["jour_semaine"]

    jours = {
        0: "lun",
        1: "mar",
        2: "mer",
        3: "jeu",
        4: "ven",
        5: "sam",
        6: "dim"
    }

    df["jour_semaine"] = df["date"].dt.dayofweek.map(jours)

    df["jour_incoherent"] = (
        df["jour_semaine_original"] != df["jour_semaine"]
    )

    # Conservation des ventes initiales
    df["billets_vendus_original"] = df["billets_vendus"]

    # Ventes nulles incompatibles avec les billets recensés
    evenements_anormaux = ["EV303", "EV355", "EV374"]

    df.loc[
        df["evenement_id"].isin(evenements_anormaux),
        "billets_vendus"
    ] = float("nan")

    # Calcul du taux de remplissage
    df["taux_remplissage"] = (
        df["billets_vendus"] / df["capacite"]
    )

    # Estimation du chiffre d'affaires billetterie
    df["ca_billetterie_estime"] = (
        df["billets_vendus"] * df["prix_moyen_eur"]
    )

    return df


def nettoyer_billets(df):
    df = df.drop_duplicates().copy()

    # Conversion des variables binaires
    correspondance = {"oui": 1, "non": 0}

    df["deja_venu"] = df["deja_venu"].map(correspondance)

    df["revient_saison_suivante"] = (
        df["revient_saison_suivante"].map(correspondance)
    )

    # Création de la cible de consommation au bar
    df["consomme_bar"] = (
        df["conso_bar_eur"] > 0
    ).astype("Int64")

    # Une consommation inconnue n'est pas une non-consommation
    df.loc[
        df["conso_bar_eur"].isna(),
        "consomme_bar"
    ] = pd.NA

    # Identification des arrivées tardives
    df["arrivee_tardive"] = (
        df["arrivee_min_avant"] < 0
    ).astype(int)

    return df


def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)

    evenements = pd.read_csv(RAW / "Dome_evenements.csv")
    billets = pd.read_csv(RAW / "Dome_billets.csv")

    evenements = nettoyer_evenements(evenements)
    billets = nettoyer_billets(billets)

    evenements.to_csv(
        PROCESSED / "evenements_clean.csv",
        index=False
    )

    billets.to_csv(
        PROCESSED / "billets_clean.csv",
        index=False
    )

    print("Nettoyage terminé.")
    print("Événements :", evenements.shape)
    print("Billets :", billets.shape)


if __name__ == "__main__":
    main()

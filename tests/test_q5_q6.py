"""Tests des questions 5 et 6 : donnees sans doublon, aucune variable
inconnue a l'achat dans le modele, chiffres cites dans le README.

Les tableaux sont ceux ecrits par src/q5_q6_consommation_bar.py.
"""
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
METRICS = ROOT / "results" / "metrics"

# Ce que l'on ne connait pas au moment de l'achat du billet
INCONNUES_A_L_ACHAT = [
    "arrivee",
    "revient_saison_suivante",
    "conso_bar",
    "billets_vendus",
    "taux_remplissage",
    "ca_billetterie",
    "jour_semaine",
]


def charger_donnees():
    billets = pd.read_csv(DATA / "billets_clean.csv")
    evenements = pd.read_csv(DATA / "evenements_clean.csv")
    return billets, evenements


def test_aucun_doublon_apres_fusion():
    billets, evenements = charger_donnees()
    df = billets.merge(evenements, on="evenement_id", how="left")

    assert billets["billet_id"].is_unique
    assert evenements["evenement_id"].is_unique
    # Effectifs annonces dans docs/audit_donnees.md
    assert len(df) == len(billets) == 700
    assert len(evenements) == 96
    assert df["consomme_bar"].notna().sum() == 686


def test_consommation_inconnue_jamais_comptee_comme_nulle():
    billets, _ = charger_donnees()
    inconnus = billets[billets["conso_bar_eur"].isna()]

    assert len(inconnus) == 14
    assert inconnus["consomme_bar"].isna().all()


def test_table_des_zones():
    zones = pd.read_csv(METRICS / "q5_consommation_zones.csv").set_index("zone")

    assert zones["billets"].sum() == 686
    assert zones["consommateurs"].sum() == 614
    assert zones.loc["loge", "billets"] == 45
    assert zones.loc["loge", "consommateurs"] == 45
    assert zones["part_du_public"].sum() == pytest.approx(1)
    assert zones["part_des_depenses"].sum() == pytest.approx(1)


def test_aucune_variable_inconnue_a_l_achat_dans_le_modele():
    variables = pd.read_csv(METRICS / "q5_coefficients.csv")["variable"]

    for variable in variables:
        for inconnue in INCONNUES_A_L_ACHAT:
            assert inconnue not in variable


def test_performances_citees_dans_le_readme():
    perf = pd.read_csv(METRICS / "q5_performance.csv").set_index("jeu")

    assert perf.loc["apprentissage", "effectif"] == 459
    assert perf.loc["test", "effectif"] == 198
    assert perf.loc["test", "exactitude"] == pytest.approx(0.899, abs=5e-4)
    assert perf.loc["test", "non_consommateurs"] == 20
    assert perf.loc["test", "non_consommateurs_reperes"] == 0
    # Le modele ne fait pas mieux que la reference
    assert perf.loc["test", "exactitude"] == pytest.approx(
        perf.loc["reference_test", "exactitude"]
    )


def test_ciblage_cite_dans_le_readme():
    ciblage = pd.read_csv(METRICS / "q6_ciblage.csv").set_index("strategie")
    perdues = ciblage["offres_perdues_pour_3000"]

    assert (ciblage["billets_cibles"] == 104).all()
    assert perdues["au hasard"] == pytest.approx(303, abs=1)
    assert perdues["classement du modele"] == pytest.approx(231, abs=1)
    assert perdues["regle par zone"] == pytest.approx(208, abs=1)
    # Une offre perdue = un cible qui ne consomme pas
    assert perdues.to_numpy() == pytest.approx(
        (3000 * (1 - ciblage["part_qui_consomme"])).to_numpy()
    )


def test_dossier_q5_q6_a_jour():
    # Q5_Q6/ regroupe des copies : elles doivent rester identiques aux originaux
    copies = {
        "Code/q5_q6_consommation_bar.py": "src/q5_q6_consommation_bar.py",
        "Q5_Consommation/q5_consommation_zones.csv": "results/metrics/q5_consommation_zones.csv",
        "Q5_Consommation/q5_coefficients.csv": "results/metrics/q5_coefficients.csv",
        "Q5_Consommation/q5_performance.csv": "results/metrics/q5_performance.csv",
        "Q5_Consommation/q5_consommation_zones.png": "results/figures/q5_consommation_zones.png",
        "Q5_Consommation/q5_coefficients.png": "results/figures/q5_coefficients.png",
        "Q5_Consommation/q5_matrice_confusion.png": "results/figures/q5_matrice_confusion.png",
        "Q6_Ciblage/q6_ciblage.csv": "results/metrics/q6_ciblage.csv",
        "Q6_Ciblage/q6_cibles_par_zone.csv": "results/metrics/q6_cibles_par_zone.csv",
        "Q6_Ciblage/q6_soiree_moyenne.csv": "results/metrics/q6_soiree_moyenne.csv",
        "Q6_Ciblage/q6_heure_arrivee.csv": "results/metrics/q6_heure_arrivee.csv",
        "Q6_Ciblage/q6_offres_perdues.png": "results/figures/q6_offres_perdues.png",
        "Q6_Ciblage/q6_cibles_par_zone.png": "results/figures/q6_cibles_par_zone.png",
    }

    for copie, original in copies.items():
        assert (ROOT / "Q5_Q6" / copie).read_bytes() == (ROOT / original).read_bytes()


def test_plan_pour_une_soiree_moyenne():
    plan = pd.read_csv(METRICS / "q6_soiree_moyenne.csv").set_index("zone")

    assert plan["offres"].sum() == pytest.approx(3000)
    # Toutes les loges, aucun gradin haut, jamais plus d'offres que de places
    assert plan.loc["loge", "offres"] == pytest.approx(plan.loc["loge", "spectateurs"])
    assert plan.loc["gradin haut", "offres"] == 0
    assert (plan["offres"] <= plan["spectateurs"] + 1e-9).all()
    assert plan["offres_perdues"].sum() == pytest.approx(242, abs=1)
    assert plan["recettes_des_cibles_eur"].sum() == pytest.approx(25900, abs=1)

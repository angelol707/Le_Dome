from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "results/metrics"
FIGURES = ROOT / "results/figures"

df = pd.read_csv(
    ROOT / "data/processed/evenements_clean.csv"
)

colonnes = [
    "billets_vendus",
    "prix_moyen_eur",
    "capacite",
    "notoriete_artiste",
    "genre",
    "jour_semaine"
]

data = df[colonnes].dropna().copy()

data = data[
    (data["billets_vendus"] > 0)
    & (data["prix_moyen_eur"] > 0)
    & (data["capacite"] > 0)
].copy()

# Transformation logarithmique
for col in [
    "billets_vendus",
    "prix_moyen_eur",
    "capacite"
]:
    data["log_" + col] = np.log(data[col])

for col in ["genre", "jour_semaine"]:
    data[col] = data[col].astype(object)

# Régression log-log
formule = (
    "log_billets_vendus ~ log_prix_moyen_eur "
    "+ log_capacite + notoriete_artiste "
    "+ C(genre) + C(jour_semaine)"
)

modele = smf.ols(
    formule, data=data
).fit(cov_type="HC3")

print(modele.summary())

variable = "log_prix_moyen_eur"

elasticite = modele.params[variable]
p_value = modele.pvalues[variable]
bas, haut = modele.conf_int().loc[variable]

print("\nElasticité :", elasticite)
print("P-value :", p_value)
print("Intervalle de confiance :", bas, haut)

# Simulation de plusieurs politiques tarifaires
scenarios = []

ventes_initiales = data["billets_vendus"].sum()

ca_initial = (
    data["billets_vendus"]
    * data["prix_moyen_eur"]
).sum()

for variation in [-0.20, -0.10, 0, 0.05, 0.10, 0.15, 0.20]:

    nouveau_prix = (
        data["prix_moyen_eur"] * (1 + variation)
    )

    nouvelles_ventes = (
        data["billets_vendus"]
        * (1 + variation) ** elasticite
    )

    nouvelles_ventes = np.minimum(
        nouvelles_ventes,
        data["capacite"]
    )

    nouveau_ca = (
        nouveau_prix * nouvelles_ventes
    ).sum()

    scenarios.append({
        "variation_prix_pct": variation * 100,
        "billets_estimes": nouvelles_ventes.sum(),
        "variation_ventes_pct": (
            nouvelles_ventes.sum()
            / ventes_initiales - 1
        ) * 100,
        "ca_estime_eur": nouveau_ca,
        "variation_ca_pct": (
            nouveau_ca / ca_initial - 1
        ) * 100,
        "gain_ca_eur": nouveau_ca - ca_initial
    })

resultats = pd.DataFrame(scenarios)

print("\n=== SCENARIOS TARIFAIRES ===")
print(resultats.to_string(index=False))

resultats.to_csv(
    METRICS / "q2_scenarios.csv",
    index=False
)

# Incertitude du scénario +10 %
for nom, coefficient in [
    ("borne basse", bas),
    ("estimation centrale", elasticite),
    ("borne haute", haut)
]:
    ventes = np.minimum(
        data["billets_vendus"] * 1.1 ** coefficient,
        data["capacite"]
    )

    ca = (ventes * data["prix_moyen_eur"] * 1.1).sum()

    print(nom, "variation CA (%) :", (ca / ca_initial - 1) * 100)

(METRICS / "q2_regression.txt").write_text(
    modele.summary().as_text(),
    encoding="utf-8"
)

# Visualisation des scénarios
plt.figure(figsize=(10, 6))

plt.plot(
    resultats["variation_prix_pct"],
    resultats["variation_ca_pct"],
    marker="o",
    label="Chiffre d'affaires"
)

plt.plot(
    resultats["variation_prix_pct"],
    resultats["variation_ventes_pct"],
    marker="o",
    label="Billets vendus"
)

plt.axhline(0, linestyle="--")
plt.axvline(10, linestyle=":")
plt.xlabel("Variation du prix (%)")
plt.ylabel("Variation estimée (%)")
plt.title("Impact estimé des décisions tarifaires")
plt.legend()
plt.tight_layout()

plt.savefig(
    FIGURES / "q2_simulation_prix.png",
    dpi=200
)

plt.close()

print("\nQ2 terminée.")

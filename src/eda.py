from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
FIGURES = ROOT / "results" / "figures"
METRICS = ROOT / "results" / "metrics"

FIGURES.mkdir(parents=True, exist_ok=True)
METRICS.mkdir(parents=True, exist_ok=True)

e = pd.read_csv(DATA / "evenements_clean.csv")
b = pd.read_csv(DATA / "billets_clean.csv")

sns.set_theme(style="whitegrid")

# Indicateurs généraux
print("Nombre d'événements :", len(e))
print("Nombre de billets :", len(b))
print("Remplissage moyen :", e["taux_remplissage"].mean())
print("Prix moyen payé :", b["prix_paye_eur"].mean())
print("Consommation moyenne :", b["conso_bar_eur"].mean())

# Remplissage par genre
genres = e.groupby("genre")["taux_remplissage"].agg(
    ["count", "mean", "median", "std"]
).sort_values("mean", ascending=False)

print("\nRemplissage par genre :")
print(genres)
genres.to_csv(METRICS / "remplissage_genres.csv")

# Graphique 1 : remplissage par genre
plt.figure(figsize=(10, 6))
(genres["mean"] * 100).plot(kind="bar")
plt.title("Taux moyen de remplissage par genre")
plt.ylabel("Remplissage (%)")
plt.xlabel("Genre")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(FIGURES / "remplissage_genres.png", dpi=200)
plt.close()

# Graphique 2 : notoriété et remplissage
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=e,
    x="notoriete_artiste",
    y="taux_remplissage",
    hue="genre"
)
plt.title("Relation entre notoriété et remplissage")
plt.tight_layout()
plt.savefig(FIGURES / "notoriete_remplissage.png", dpi=200)
plt.close()

# Graphique 3 : prix et remplissage
plt.figure(figsize=(10, 6))
sns.regplot(
    data=e,
    x="prix_moyen_eur",
    y="taux_remplissage"
)
plt.title("Relation entre prix et remplissage")
plt.tight_layout()
plt.savefig(FIGURES / "prix_remplissage.png", dpi=200)
plt.close()

# Graphique 4 : consommation par zone
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=b,
    x="zone",
    y="conso_bar_eur"
)
plt.title("Consommation au bar par zone")
plt.tight_layout()
plt.savefig(FIGURES / "consommation_zones.png", dpi=200)
plt.close()

# Graphique 5 : distribution des arrivées
plt.figure(figsize=(10, 6))
sns.histplot(
    data=b,
    x="arrivee_min_avant",
    binwidth=10
)
plt.title("Distribution des horaires d'arrivée")
plt.xlabel("Minutes avant le spectacle")
plt.tight_layout()
plt.savefig(FIGURES / "distribution_arrivees.png", dpi=200)
plt.close()

# Matrice de corrélation
variables = [
    "capacite",
    "prix_moyen_eur",
    "notoriete_artiste",
    "billets_vendus",
    "taux_remplissage"
]

correlations = e[variables].corr()
correlations.to_csv(METRICS / "correlations_evenements.csv")

plt.figure(figsize=(10, 8))
sns.heatmap(
    correlations,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f"
)
plt.title("Matrice de corrélation des événements")
plt.tight_layout()
plt.savefig(FIGURES / "correlations.png", dpi=200)
plt.close()

print("\nAnalyse exploratoire terminée.")

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

ROOT = Path(__file__).resolve().parents[1]
METRICS = ROOT / "results/metrics"
FIGURES = ROOT / "results/figures"

df = pd.read_csv(
    ROOT / "data/processed/evenements_clean.csv"
)

df["date"] = pd.to_datetime(df["date"])

df = df.dropna(
    subset=["billets_vendus"]
).sort_values("date")

numeriques = [
    "capacite",
    "prix_moyen_eur",
    "notoriete_artiste"
]

categorielles = [
    "genre",
    "jour_semaine"
]

variables = numeriques + categorielles

predictions = []

# Validation chronologique glissante
for _, evenement in df.iterrows():

    date_prevision = (
        evenement["date"]
        - pd.DateOffset(months=3)
    )

    train = df[df["date"] < date_prevision]

    # Minimum d'observations pour entraîner le modèle
    if len(train) < 35:
        continue

    preprocessing = ColumnTransformer([
        (
            "numeriques",
            make_pipeline(
                SimpleImputer(strategy="median"),
                StandardScaler()
            ),
            numeriques
        ),
        (
            "categories",
            OneHotEncoder(handle_unknown="ignore"),
            categorielles
        )
    ])

    modele = make_pipeline(
        preprocessing,
        Ridge(alpha=1.0)
    )

    modele.fit(
        train[variables],
        train["taux_remplissage"]
    )

    X_test = pd.DataFrame([evenement])[variables]

    remplissage = modele.predict(X_test)[0]

    # Empêcher les prédictions impossibles
    remplissage = np.clip(remplissage, 0, 1)

    prediction = remplissage * evenement["capacite"]

    # Modèle naïf de comparaison
    baseline = (
        train["taux_remplissage"].mean()
        * evenement["capacite"]
    )

    predictions.append({
        "evenement_id": evenement["evenement_id"],
        "date": evenement["date"],
        "date_prevision": date_prevision,
        "genre": evenement["genre"],
        "ventes_reelles": evenement["billets_vendus"],
        "ventes_predites": prediction,
        "baseline": baseline,
        "n_train": len(train)
    })

resultats = pd.DataFrame(predictions)

resultats["erreur"] = (
    resultats["ventes_predites"]
    - resultats["ventes_reelles"]
)

resultats["erreur_absolue"] = (
    resultats["erreur"].abs()
)

y = resultats["ventes_reelles"]
pred = resultats["ventes_predites"]

mae = mean_absolute_error(y, pred)
rmse = np.sqrt(mean_squared_error(y, pred))
r2 = r2_score(y, pred)

mae_baseline = mean_absolute_error(
    y, resultats["baseline"]
)

metrics = pd.DataFrame([{
    "evenements_testes": len(resultats),
    "MAE": mae,
    "RMSE": rmse,
    "R2": r2,
    "MAE_baseline": mae_baseline,
    "amelioration_pct": (
        1 - mae / mae_baseline
    ) * 100
}])

print("\n=== Q3 : PERFORMANCE GLOBALE ===")
print(metrics.to_string(index=False))

metrics.to_csv(
    METRICS / "q3_performance.csv",
    index=False
)

resultats.to_csv(
    METRICS / "q3_predictions.csv",
    index=False
)

# Q4 : analyse des erreurs par genre
genres = resultats.groupby("genre").agg(
    effectif=("erreur", "count"),
    MAE=("erreur_absolue", "mean"),
    biais=("erreur", "mean"),
    RMSE=("erreur", lambda x: np.sqrt((x**2).mean()))
)

genres = genres.sort_values(
    "MAE", ascending=False
)

print("\n=== Q4 : PERFORMANCE PAR GENRE ===")
print(genres)

genres.to_csv(
    METRICS / "q4_erreurs_genres.csv"
)

# Graphique Q3 : ventes réelles et prédites
plt.figure(figsize=(12, 6))

plt.plot(
    resultats["date"],
    y,
    marker="o",
    label="Ventes réelles"
)

plt.plot(
    resultats["date"],
    pred,
    marker="o",
    label="Prévisions"
)

plt.ylabel("Billets vendus")
plt.title("Prévisions réalisées trois mois avant")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    FIGURES / "q3_predictions.png",
    dpi=200
)

plt.close()

# Graphique Q4 : erreur par genre
plt.figure(figsize=(10, 6))

genres["MAE"].sort_values().plot(kind="barh")

plt.xlabel("Erreur absolue moyenne en billets")
plt.title("Fiabilité des prévisions selon le genre")
plt.tight_layout()

plt.savefig(
    FIGURES / "q4_mae_genres.png",
    dpi=200
)

plt.close()

# Graphique Q4 : biais par genre
plt.figure(figsize=(10, 6))

genres["biais"].sort_values().plot(kind="barh")

plt.axvline(0, linestyle="--")
plt.xlabel("Biais moyen en billets")
plt.title("Surestimation et sous-estimation des ventes")
plt.tight_layout()

plt.savefig(
    FIGURES / "q4_biais_genres.png",
    dpi=200
)

plt.close()

print("\nQ3 et Q4 terminées.")

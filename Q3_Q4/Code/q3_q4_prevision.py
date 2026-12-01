import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Charger et regarder (TP regression, etape 1).
# Le fichier prepare est commun au groupe. Executer depuis la racine du depot.
df = pd.read_csv("data/processed/evenements_clean.csv")
print("Dimensions initiales :", df.shape)

# Exclure les lignes dont la cible ou une variable utile est inconnue.
# Ne pas remplacer les ventes manquantes par zero.
colonnes = ["capacite", "notoriete_artiste"]
df = df.dropna(subset=colonnes + ["billets_vendus", "date", "genre"]).copy()
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")
print("Evenements complets :", len(df))
print(df[colonnes + ["billets_vendus"]].describe())

# 2. Separer avant d'apprendre (TP regression, etape 6).
# Adaptation metier : derniers 30 % en test, sans melange.
# Les ventes des trois mois precedant le premier test sont inconnues
# a sa date de prevision : elles ne servent pas a l'apprentissage.
train, test = train_test_split(df, test_size=0.3, shuffle=False)
date_limite = test["date"].min() - pd.DateOffset(months=3)
train = train[train["date"] < date_limite]
print("Apprentissage :", len(train))
print("Test :", len(test))
print("Ecart temporel :", len(df) - len(train) - len(test))
print("Date limite :", date_limite.date())

X_tr = train[colonnes]
X_te = test[colonnes]
y_tr = train["billets_vendus"]
y_te = test["billets_vendus"]

# Observer les relations sur l'apprentissage avant de lancer le modele.
for colonne in colonnes:
    plt.figure()
    plt.scatter(X_tr[colonne], y_tr)
    plt.xlabel(colonne)
    plt.ylabel("Billets vendus")
    plt.title("Q3 - Exploration : " + colonne)
    plt.tight_layout()
    plt.savefig("results/figures/q3_" + colonne + ".png")
    plt.close()

# 3. Reference : la moyenne de l'apprentissage (TP, etape 2).
reference = [y_tr.mean()] * len(y_te)

# 4. Ajuster et predire (TP, etape 3 ; cours, p. 19).
modele = LinearRegression()
modele.fit(X_tr, y_tr)
pred_tr = modele.predict(X_tr)
pred_te = modele.predict(X_te)
print("Coefficients :", dict(zip(colonnes, modele.coef_)))
print("Ordonnee a l'origine :", modele.intercept_)

# 5. Evaluation (cours Evaluer un modele, p. 25).
def mesurer(y, prediction):
    mae = mean_absolute_error(y, prediction)
    rmse = mean_squared_error(y, prediction) ** 0.5
    r2 = r2_score(y, prediction)
    return mae, rmse, r2

mae, rmse, r2 = mesurer(y_te, pred_te)
mae_tr, rmse_tr, r2_tr = mesurer(y_tr, pred_tr)
mae_ref, rmse_ref, r2_ref = mesurer(y_te, reference)
metrics = pd.DataFrame([
    ["apprentissage", len(train), mae_tr, rmse_tr, r2_tr],
    ["test", len(test), mae, rmse, r2],
    ["reference_test", len(test), mae_ref, rmse_ref, r2_ref]
], columns=["jeu", "effectif", "MAE", "RMSE", "R2"])
print("\nQ3 - Performances")
print(metrics.round(3).to_string(index=False))
print("Reduction MAE (%) :", round(100 * (1 - mae / mae_ref), 2))
metrics.to_csv("results/metrics/q3_performance.csv", index=False)

# Les predictions brutes servent a l'evaluation ; ne pas cacher les erreurs.
resultats = test[["evenement_id", "date", "genre", "capacite", "billets_vendus"]].copy()
resultats = resultats.rename(columns={"billets_vendus": "ventes_reelles"})
resultats["date_prevision"] = resultats["date"] - pd.DateOffset(months=3)
resultats["ventes_predites"] = pred_te
resultats["baseline"] = reference
# Convention : positif = surestimation ; negatif = sous-estimation.
resultats["erreur"] = resultats["ventes_predites"] - resultats["ventes_reelles"]
resultats["erreur_absolue"] = resultats["erreur"].abs()
resultats["hors_capacite"] = (resultats["ventes_predites"] < 0) | (resultats["ventes_predites"] > resultats["capacite"])
print("Predictions hors capacite :", resultats["hors_capacite"].sum())
resultats.to_csv("results/metrics/q3_predictions.csv", index=False)

# Graphique Q3 : predictions et ventes observees.
plt.figure(figsize=(10, 5))
plt.plot(resultats["date"], resultats["ventes_reelles"], marker="o", label="Ventes reelles")
plt.plot(resultats["date"], resultats["ventes_predites"], marker="o", label="Previsions")
plt.ylabel("Billets")
plt.title("Q3 - Ventes reelles et previsions")
plt.legend()
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("results/figures/q3_predictions.png")
plt.close()

# Graphique des residus (cours regression, p. 18).
plt.figure()
plt.scatter(pred_te, y_te - pred_te)
plt.axhline(0, linestyle="--")
plt.xlabel("Ventes predites")
plt.ylabel("Residu (reel - predit)")
plt.title("Q3 - Residus sur le test")
plt.tight_layout()
plt.savefig("results/figures/q3_residus.png")
plt.close()

# Q4. Comparer les erreurs par genre sur le MEME test, sans reentrainer.
# groupby et moyenne : TP analyse exploratoire ; MAE/RMSE : cours evaluation.
genres = []
for genre, groupe in resultats.groupby("genre"):
    reel = groupe["ventes_reelles"]
    predit = groupe["ventes_predites"]
    genres.append([
        genre, len(groupe), mean_absolute_error(reel, predit),
        mean_squared_error(reel, predit) ** 0.5,
        groupe["erreur"].mean(),
        (groupe["erreur"] > 0).sum(), (groupe["erreur"] < 0).sum()
    ])

scores = pd.DataFrame(genres, columns=["genre", "effectif", "MAE", "RMSE", "biais", "surestimations", "sous_estimations"])
scores = scores.sort_values("MAE", ascending=False)
print("\nQ4 - Erreurs par genre")
print(scores.round(2).to_string(index=False))
scores.to_csv("results/metrics/q4_erreurs_genres.csv", index=False)

plt.figure()
plt.barh(scores["genre"], scores["MAE"])
plt.xlabel("Erreur absolue moyenne (billets)")
plt.title("Q4 - MAE par genre")
plt.tight_layout()
plt.savefig("results/figures/q4_mae_genres.png")
plt.close()

plt.figure()
plt.barh(scores["genre"], scores["biais"])
plt.axvline(0, linestyle="--")
plt.xlabel("Erreur moyenne (predit - reel, billets)")
plt.title("Q4 - Surestimation et sous-estimation")
plt.tight_layout()
plt.savefig("results/figures/q4_biais_genres.png")
plt.close()

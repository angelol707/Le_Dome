import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, confusion_matrix

# 1. Charger et regarder (TP regression, etape 1).
# Les fichiers prepares sont communs au groupe. Executer depuis la racine du depot.
billets = pd.read_csv("data/processed/billets_clean.csv")
evenements = pd.read_csv("data/processed/evenements_clean.csv")
df = billets.merge(evenements, on="evenement_id", how="left")
print("Dimensions initiales :", df.shape)

# La cible consomme_bar vaut 1 si conso_bar_eur > 0 (creee au nettoyage).
# Ne pas remplacer une consommation inconnue par zero.
df = df.dropna(subset=["consomme_bar"]).copy()
df["consomme_bar"] = df["consomme_bar"].astype(int)
print("Billets a consommation connue :", len(df))
print("Part qui consomme :", round(df["consomme_bar"].mean(), 4))
print("Depense moyenne par spectateur :", round(df["conso_bar_eur"].mean(), 2))

# 2. Comparer les zones avant de modeliser.
# groupby et moyenne : TP analyse exploratoire.
zones = df.groupby("zone").agg(
    billets=("consomme_bar", "size"),
    consommateurs=("consomme_bar", "sum"),
    part_qui_consomme=("consomme_bar", "mean"),
    depense_moyenne_eur=("conso_bar_eur", "mean"),
    depense_totale_eur=("conso_bar_eur", "sum")
)
zones["part_du_public"] = zones["billets"] / zones["billets"].sum()
zones["part_des_depenses"] = zones["depense_totale_eur"] / zones["depense_totale_eur"].sum()
zones = zones.sort_values("part_qui_consomme", ascending=False)
print("\nQ5 - Consommation par zone")
print(zones.round(3).to_string())
zones.reset_index().to_csv("results/metrics/q5_consommation_zones.csv", index=False)

plt.figure()
plt.bar(zones.index, 100 * zones["part_qui_consomme"])
plt.ylabel("Spectateurs qui consomment (%)")
plt.title("Q5 - Consommation au bar par zone")
plt.tight_layout()
plt.savefig("results/figures/q5_consommation_zones.png")
plt.close()

# 3. Garder ce qui est connu a l'achat du billet.
# Exclus : l'heure d'arrivee (connue le soir meme), le retour la saison
# suivante (futur), les ventes finales et le jour (fiabilite incertaine,
# comme en Q3). La position du siege est resumee par la zone.
numeriques = [
    "prix_paye_eur", "achat_jours_avant", "age", "deja_venu",
    "capacite", "prix_moyen_eur", "notoriete_artiste"
]
categories = ["zone", "genre"]
complets = df.dropna(subset=numeriques).copy()
print("\nBillets complets :", len(complets))

# Une colonne 0/1 par zone et par genre ; la fosse et le concert pop
# servent de point de comparaison.
X = pd.get_dummies(complets[numeriques + categories], columns=categories, drop_first=True, dtype=float)
y = complets["consomme_bar"]

# 4. Separer avant d'apprendre (TP regression, etape 6).
# Adaptation : stratify garde la meme part de non-consommateurs
# dans l'apprentissage et dans le test.
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)
print("Apprentissage :", len(X_tr))
print("Test :", len(X_te))

# 5. Reference : la moyenne de l'apprentissage (TP, etape 2).
# Elle depasse 0,5 : la reference annonce "consomme" pour tout le monde.
reference = [int(y_tr.mean() >= 0.5)] * len(y_te)
print("Moyenne de l'apprentissage :", round(y_tr.mean(), 4))

# 6. Ajuster et predire (TP, etape 3).
# Variables centrees-reduites pour comparer les coefficients entre eux.
echelle = StandardScaler()
modele = LogisticRegression(max_iter=1000)
modele.fit(echelle.fit_transform(X_tr), y_tr)
pred_tr = modele.predict(echelle.transform(X_tr))
pred_te = modele.predict(echelle.transform(X_te))
proba_te = modele.predict_proba(echelle.transform(X_te))[:, 1]

coefficients = pd.DataFrame({"variable": X.columns, "coefficient": modele.coef_[0]})
coefficients = coefficients.sort_values("coefficient")
print("\nQ5 - Coefficients (variables centrees-reduites)")
print(coefficients.round(3).to_string(index=False))
coefficients.to_csv("results/metrics/q5_coefficients.csv", index=False)

plt.figure()
plt.barh(coefficients["variable"], coefficients["coefficient"])
plt.axvline(0, linestyle="--")
plt.xlabel("Coefficient (variable centree-reduite)")
plt.title("Q5 - Coefficients de la regression logistique")
plt.tight_layout()
plt.savefig("results/figures/q5_coefficients.png")
plt.close()

# 7. Evaluation sur le test, face a la reference : exactitude et matrice de confusion.
def mesurer(y, prediction):
    exactitude = accuracy_score(y, prediction)
    vn, fp, fn, vp = confusion_matrix(y, prediction, labels=[0, 1]).ravel()
    return exactitude, vn + fp, vn

metrics = pd.DataFrame([
    ["apprentissage", len(y_tr), *mesurer(y_tr, pred_tr)],
    ["test", len(y_te), *mesurer(y_te, pred_te)],
    ["reference_test", len(y_te), *mesurer(y_te, reference)]
], columns=["jeu", "effectif", "exactitude", "non_consommateurs", "non_consommateurs_reperes"])
print("\nQ5 - Performances")
print(metrics.round(3).to_string(index=False))
metrics.to_csv("results/metrics/q5_performance.csv", index=False)

ConfusionMatrixDisplay.from_predictions(
    y_te, pred_te, labels=[0, 1],
    display_labels=["Ne consomme pas", "Consomme"], cmap="Blues", colorbar=False
)
plt.xlabel("Prediction")
plt.ylabel("Realite")
plt.title("Q5 - Matrice de confusion sur le test")
plt.tight_layout()
plt.savefig("results/figures/q5_matrice_confusion.png")
plt.close()

# Q6. Classer les billets du MEME test par probabilite predite, sans reentrainer.
# 3 000 offres pour une soiree moyenne : part du public que l'on peut cibler.
spectateurs = evenements["billets_vendus"].mean()
part_ciblee = 3000 / spectateurs
print("\nSpectateurs par soiree (moyenne) :", round(spectateurs))
print("Part du public ciblee :", round(part_ciblee, 4))

test = complets.loc[X_te.index].copy()
test["proba"] = proba_te
test = test.sort_values("proba", ascending=False)
n_cibles = int(round(part_ciblee * len(test)))
cibles = test.head(n_cibles)

# Regle simple a comparer au modele : toutes les loges, puis la fosse et le
# gradin bas sans distinction, le gradin haut en dernier. L'ordre vient des
# taux observes sur l'apprentissage (groupby : TP analyse exploratoire).
train = complets.loc[X_tr.index]
print("\nPart qui consomme par zone (apprentissage)")
print(train.groupby("zone")["consomme_bar"].mean().round(3).sort_values(ascending=False).to_string())
loges = test[test["zone"] == "loge"]
milieu = test[test["zone"].isin(["fosse", "gradin bas"])]
consommateurs_regle = loges["consomme_bar"].sum() + (n_cibles - len(loges)) * milieu["consomme_bar"].mean()

# Une offre envoyee a quelqu'un qui ne consomme pas est une offre perdue.
ciblage = pd.DataFrame([
    ["au hasard", test["consomme_bar"].mean()],
    ["classement du modele", cibles["consomme_bar"].mean()],
    ["regle par zone", consommateurs_regle / n_cibles]
], columns=["strategie", "part_qui_consomme"])
ciblage["billets_cibles"] = n_cibles
ciblage["offres_perdues_pour_3000"] = 3000 * (1 - ciblage["part_qui_consomme"])
print("\nQ6 - Ciblage sur le test")
print(ciblage.round(3).to_string(index=False))
ciblage.to_csv("results/metrics/q6_ciblage.csv", index=False)

plt.figure()
plt.barh(ciblage["strategie"], ciblage["offres_perdues_pour_3000"])
plt.xlabel("Offres perdues pour 3 000 envoyees")
plt.title("Q6 - Offres perdues selon le ciblage")
plt.tight_layout()
plt.savefig("results/figures/q6_offres_perdues.png")
plt.close()

# Qui le modele place-t-il en tete ? Part de chaque zone parmi les cibles.
par_zone = pd.DataFrame({
    "billets_test": test["zone"].value_counts(),
    "billets_cibles": cibles["zone"].value_counts()
}).fillna(0)
par_zone["part_ciblee"] = par_zone["billets_cibles"] / par_zone["billets_test"]
par_zone = par_zone.sort_values("part_ciblee", ascending=False)
print("\nQ6 - Zones des billets cibles par le modele")
print(par_zone.round(3).to_string())
par_zone.reset_index(names="zone").to_csv("results/metrics/q6_cibles_par_zone.csv", index=False)

plt.figure()
plt.barh(par_zone.index, 100 * par_zone["part_ciblee"])
plt.xlabel("Billets de la zone cibles par le modele (%)")
plt.title("Q6 - Zones des spectateurs cibles")
plt.tight_layout()
plt.savefig("results/figures/q6_cibles_par_zone.png")
plt.close()

# Plan pour une soiree moyenne, avec les taux des 686 billets : les spectateurs
# sont repartis selon la part de chaque zone, puis les 3 000 offres sont
# servies dans l'ordre de la regle.
plan = zones[["part_du_public", "part_qui_consomme", "depense_moyenne_eur"]].copy()
plan["spectateurs"] = plan["part_du_public"] * spectateurs
plan["offres"] = 0.0
plan.loc["loge", "offres"] = plan.loc["loge", "spectateurs"]
reste = 3000 - plan.loc["loge", "offres"]
milieu = ["fosse", "gradin bas"]
plan.loc[milieu, "offres"] = reste * plan.loc[milieu, "spectateurs"] / plan.loc[milieu, "spectateurs"].sum()
plan["offres_perdues"] = plan["offres"] * (1 - plan["part_qui_consomme"])
plan["recettes_bar_eur"] = plan["spectateurs"] * plan["depense_moyenne_eur"]
plan["recettes_des_cibles_eur"] = plan["offres"] * plan["depense_moyenne_eur"]
print("\nQ6 - Plan pour une soiree moyenne")
print(plan.round(2).to_string())
print("Offres perdues avec la regle :", round(plan["offres_perdues"].sum()))
print("Offres perdues au hasard :", round(3000 * (1 - df["consomme_bar"].mean())))
print("Recettes du bar :", round(plan["recettes_bar_eur"].sum()))
print("Recettes du bar chez les cibles :", round(plan["recettes_des_cibles_eur"].sum()))
plan.reset_index().to_csv("results/metrics/q6_soiree_moyenne.csv", index=False)

# Piste : l'heure d'arrivee, connue seulement le soir meme.
df["arrivee"] = pd.cut(
    df["arrivee_min_avant"], [-1000, 0, 31, 61, 1000], right=False,
    labels=["apres le debut", "0 a 30 min avant", "31 a 60 min avant", "plus de 60 min avant"]
)
arrivee = df.groupby("arrivee", observed=True)["consomme_bar"].agg(["size", "sum", "mean"])
arrivee.columns = ["billets", "consommateurs", "part_qui_consomme"]
print("\nQ6 - Consommation selon l'heure d'arrivee")
print(arrivee.round(3).to_string())
arrivee.reset_index().to_csv("results/metrics/q6_heure_arrivee.csv", index=False)

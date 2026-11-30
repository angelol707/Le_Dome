import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder

# 1. Charger les données 
evenements = pd.read_csv("Data/Dome_evenements.csv")
evenements["taux_remplissage"] = evenements["billets_vendus"] / evenements["capacite"]
evenements = evenements.dropna(subset=["notoriete_artiste"])

# 2. Préparer les variables 
le_jour  = LabelEncoder()
evenements["genre_enc"] = le_genre.fit_transform(evenements["genre"])
evenements["jour_enc"]  = le_jour.fit_transform(evenements["jour_semaine"])

X = evenements[["genre_enc", "jour_enc", "capacite", "prix_moyen_eur", "notoriete_artiste"]]

# 3. Entraîner les modèles 
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Régression → prédit le taux exact (ex: 0.76)
regression = LinearRegression()
regression.fit(X_scaled, evenements["taux_remplissage"])

# Classification → prédit la classe (Faible / Moyen / Élevé)
def classe(taux):
    if taux < 0.55:   return "Faible"
    elif taux < 0.75: return "Moyen"
    else:             return "Élevé"

evenements["classe"] = evenements["taux_remplissage"].apply(classe)

classification = LogisticRegression(max_iter=1000)
classification.fit(X_scaled, evenements["classe"])

# 4. Prédire pour un nouvel événement 
nouvel_evenement = pd.DataFrame([{
    "genre_enc":         le_genre.transform(["rap"])[0],
    "jour_enc":          le_jour.transform(["ven"])[0],
    "capacite":          9800,
    "prix_moyen_eur":    55.0,
    "notoriete_artiste": 70.0,
}])

nouvel_evenement_scaled = scaler.transform(nouvel_evenement)

taux   = regression.predict(nouvel_evenement_scaled)[0]
classe = classification.predict(nouvel_evenement_scaled)[0]

# 5. Afficher le résultat 
probas = dict(zip(classification.classes_, classification.predict_proba(nouvel_evenement_scaled)[0]))

print("=" * 46)
print(f"  Taux de remplissage : {taux:.1%}")
print(f"  Billets estimés     : ~{int(taux * 9800)} / 9800")
print()
print(f"  Classe prédite      : {classe}")
print("  Probabilités :")
for c, p in sorted(probas.items(), key=lambda x: -x[1]):
    barre = "█" * int(p * 30)
    print(f"    {c:<8} {p:.1%}  {barre}")
print("=" * 46)

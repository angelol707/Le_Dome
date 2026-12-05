import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder

# ── 1. Charger les données ────────────────────────────────────────────────────
evenements = pd.read_csv("Data/Dome_evenements.csv")
billets    = pd.read_csv("Data/Dome_billets.csv")

evenements["taux_remplissage"] = evenements["billets_vendus"] / evenements["capacite"]
evenements = evenements.dropna(subset=["notoriete_artiste"])

# Consommation bar moyenne par genre (depuis les billets réels)
df = billets.merge(evenements[["evenement_id", "genre"]], on="evenement_id", how="left")
conso_par_genre = df.groupby("genre")["conso_bar_eur"].mean()
conso_globale   = billets["conso_bar_eur"].mean()

# ── 2. Préparer les variables ─────────────────────────────────────────────────
le_genre = LabelEncoder()
le_jour  = LabelEncoder()
evenements["genre_enc"] = le_genre.fit_transform(evenements["genre"])
evenements["jour_enc"]  = le_jour.fit_transform(evenements["jour_semaine"])

X = evenements[["genre_enc", "jour_enc", "capacite", "prix_moyen_eur", "notoriete_artiste"]]

# ── 3. Entraîner les modèles ──────────────────────────────────────────────────
scaler   = StandardScaler()
X_scaled = scaler.fit_transform(X)

regression = LinearRegression()
regression.fit(X_scaled, evenements["taux_remplissage"])

def categoriser(taux):
    if taux < 0.55:   return "Faible"
    elif taux < 0.75: return "Moyen"
    else:             return "Élevé"

evenements["classe"] = evenements["taux_remplissage"].apply(categoriser)

classification = LogisticRegression(max_iter=1000)
classification.fit(X_scaled, evenements["classe"])

# ── 4. Prédire pour un nouvel événement ──────────────────────────────────────
genre            = "rap"
jour_semaine     = "ven"
capacite         = 9800
prix_moyen_eur   = 55.0*1.1 #un test sur limpact de augmentation de 10% sur le prix moyen
notoriete        = 70.0

nouvel_evenement = pd.DataFrame([{
    "genre_enc":         le_genre.transform([genre])[0],
    "jour_enc":          le_jour.transform([jour_semaine])[0],
    "capacite":          capacite,
    "prix_moyen_eur":    prix_moyen_eur,
    "notoriete_artiste": notoriete,
}])

X_new  = scaler.transform(nouvel_evenement)
taux   = float(np.clip(regression.predict(X_new)[0], 0, 1))
classe = classification.predict(X_new)[0]
probas = dict(zip(classification.classes_, classification.predict_proba(X_new)[0]))

billets_estimes = int(taux * capacite)
places_vides    = capacite - billets_estimes

# ── Gain attendu au bar ───────────────────────────────────────────────────────
conso_moy   = conso_par_genre.get(genre, conso_globale)
gain_bar    = billets_estimes * conso_moy
gain_total  = billets_estimes * prix_moyen_eur + gain_bar

# ── Dispositif d'accueil par créneau ─────────────────────────────────────────
if taux >= 0.75:
    entrees_ouvertes = "Toutes (4/4)"
    bars_ouverts     = "Tous (6/6)"
    agents_accueil   = "20 agents"
    agents_securite  = "15 agents"
elif taux >= 0.55:
    entrees_ouvertes = "Standard (3/4)"
    bars_ouverts     = "Partiel (4/6)"
    agents_accueil   = "14 agents"
    agents_securite  = "10 agents"
else:
    entrees_ouvertes = "Réduit (2/4)"
    bars_ouverts     = "Réduit (2/6)"
    agents_accueil   = "8 agents"
    agents_securite  = "6 agents"

# ── Offres ciblées ────────────────────────────────────────────────────────────
offres = []
if classe == "Faible":
    offres.append("→ Promo last-minute  : -20% sur les billets restants J-7")
    offres.append("→ Pack duo           : 2 billets + 2 consommations")
if classe == "Moyen":
    offres.append("→ Upgrade de zone    : passage fosse → loge à -15%")
    offres.append("→ Offre early-bird   : achat J-30 = boisson offerte")
if classe == "Élevé":
    offres.append("→ Pack VIP           : loge + cocktail de bienvenue")
    offres.append("→ Vente de goodies   : stand merchandising à prévoir")
if places_vides > 1000:
    offres.append(f"→ {places_vides} places disponibles : campagne réseaux sociaux J-14")

# ── 5. Afficher le résultat ───────────────────────────────────────────────────
print("=" * 50)
print("  PRÉVISION DE REMPLISSAGE")
print("=" * 50)
print(f"  Taux prédit     : {taux:.1%}")
print(f"  Billets vendus  : ~{billets_estimes} / {capacite}")
print(f"  Places vides    : ~{places_vides}")
print()
print(f"  Classe prédite  : {classe}")
for c, p in sorted(probas.items(), key=lambda x: -x[1]):
    barre = "█" * int(p * 30)
    print(f"    {c:<8} {p:.1%}  {barre}")

print()
print("  GAIN ATTENDU AU BAR")
print("-" * 50)
print(f"  Conso moy / billet  : {conso_moy:.2f} €")
print(f"  Revenus bar estimés : {gain_bar:,.0f} €")
print(f"  Revenus billets     : {billets_estimes * prix_moyen_eur:,.0f} €")
print(f"  Total estimé        : {gain_total:,.0f} €")

print()
print("  DISPOSITIF D'ACCUEIL")
print("-" * 50)
print(f"  Entrées ouvertes    : {entrees_ouvertes}")
print(f"  Bars ouverts        : {bars_ouverts}")
print(f"  Agents accueil      : {agents_accueil}")
print(f"  Agents sécurité     : {agents_securite}")

print()
print("  OFFRES CIBLÉES")
print("-" * 50)
for offre in offres:
    print(f"  {offre}")
print("=" * 50)

## Q4 — Fiabilité des prévisions par genre

**Méthode.** Sur les mêmes 28 prédictions de test, sans réentraîner le modèle,
calculer l'effectif, la MAE, la RMSE et la moyenne des erreurs signées
(prédit moins réel) avec les métriques du cours d'évaluation p. 25 et les
comparaisons par groupe du TP d'analyse exploratoire. Compter aussi les
surestimations et sous-estimations pour distinguer biais et erreur absolue.

| Genre | Effectif | MAE (billets) | Biais (billets) |
|---|---:|---:|---:|
| Humour | 3 | 1252 | -629 |
| Spectacle | 4 | 1145 | -628 |
| Rap | 3 | 941 | +941 |
| Concert pop | 5 | 890 | +628 |
| Rock | 9 | 602 | +62 |
| Sport | 4 | 534 | -229 |

**Recommandation.** Vérifier en priorité les prévisions d'humour et de
spectacle, qui présentent les plus grandes erreurs absolues. Sur le test,
les trois événements rap sont surestimés : signaler ce risque aux producteurs.
Ne pas appliquer de correction systématique à partir de si petits effectifs.
Le sport et le rock sont mieux prédits sur ce test, mais cela ne démontre
pas une performance stable sur toutes les saisons.

Exécution depuis la racine du dépôt : `python src/q3_q4_prevision.py`.

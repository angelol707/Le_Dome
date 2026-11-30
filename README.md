# Le_Dome
## Q2 — Elasticite-prix

Methode : regression logarithmique multiple avec
controle de la capacite, de la notoriete, du genre
et du jour de la semaine.

Le modele log-log permet d'interpreter directement
le coefficient du prix comme une elasticite.

Sur 92 evenements complets :
- Elasticite estimee : -0,164.
- P-value : 0,00145.
- Intervalle de confiance : [-0,265 ; -0,063].
- Hausse tarifaire de 10 % :
  ventes simulees -1,55 %, chiffre d'affaires +8,30 %.

Recommandation : tester une hausse tarifaire progressive.

Limites : association non causale, unites a confirmer
et absence d'experimentation tarifaire controlee.

## Q3 — Prévision des ventes à trois mois

**Question métier.** Estimer le nombre de billets vendus avant un événement.

**Méthode.** Régression linéaire multiple (`LinearRegression`), cours de
régression p. 19 et TP étapes 2, 3 et 6. La cible est `billets_vendus` ;
les entrées sont `capacite` et `notoriete_artiste`. Elles décrivent l'événement
sans utiliser ses ventes finales. Le prix moyen est écarté car sa disponibilité
à trois mois n'est pas démontrée. Les jours sont écartés car leur fiabilité
est incertaine. La notoriété et la capacité sont supposées connues à trois mois.
La régression convient car la cible est numérique et les coefficients sont
interprétables. Le modèle de référence prédit la moyenne d'apprentissage.

**Préparation et validation.** 92 événements complets sur 96 nettoyés :
3 ventes incohérentes et 1 autre événement sans notoriété sont exclus.
Le TP utilise un partage aléatoire 70/30 ; ici, le dernier 30 % est réservé
au test et les 20 événements dans la période intermédiaire sont écartés
pour respecter l'horizon métier de trois mois. L'apprentissage utilise
44 événements du 01/09/2025 au 24/02/2026 ; le test utilise 28 événements
du 27/05/2026 au 16/09/2026. Aucune vente postérieure au 27/02/2026
n'entre dans l'apprentissage. Ce découpage est une adaptation du sujet,
pas un nouvel algorithme. MAE, RMSE, R² et graphique des résidus sont
les outils du cours. Les scores portent sur les prédictions brutes.

| Jeu | MAE (billets) | RMSE (billets) | R² |
|---|---:|---:|---:|
| Apprentissage | 881 | 1076 | 0,547 |
| Test | 827 | 1000 | 0,692 |
| Moyenne de référence (test) | 1390 | 1804 | -0,004 |

Équation estimée : ventes = 1845,84 + 0,21247 × capacité + 38,37643 × notoriété.
À capacité identique, 10 points de notoriété supplémentaires sont associés
à environ 384 billets de plus. Ce n'est pas un effet causal.

**Recommandation.** Utiliser le modèle comme aide à la prévision, avec une
erreur absolue moyenne historique de 827 billets (40,48 % de moins que la
référence). Vérifier que la capacité et la notoriété sont disponibles à J-3 mois.
Deux prévisions dépassent la capacité : vérifier ces cas et ne jamais
annoncer davantage de billets que de places. La RMSE ou la MAE ne constitue
pas un intervalle de prévision garanti. Les dates, unités et faible effectif
limitent la généralisation ; aucun gain en euros n'est démontré.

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

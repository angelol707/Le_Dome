# Le Dôme — Questions 3 et 4

## Objectif

Prévoir les ventes de billets trois mois avant
un événement et évaluer la fiabilité des
prévisions selon le genre de programmation.

## Question 3 — Prévision des ventes

Méthode : régression linéaire multiple.

Variables explicatives :
- Capacité de la salle
- Notoriété de l'artiste

Variable cible :
- Nombre de billets vendus

Résultats sur 28 événements de test :
- MAE : 827,30 billets
- RMSE : 999,61 billets
- R² : 0,692
- Réduction de la MAE : 40,48 %

## Question 4 — Evaluation par genre

| Genre | Effectif | MAE | Biais |
|---|---:|---:|---:|
| Humour | 3 | 1252 | -629 |
| Spectacle | 4 | 1145 | -628 |
| Rap | 3 | 941 | +941 |
| Concert pop | 5 | 890 | +628 |
| Rock | 9 | 602 | +62 |
| Sport | 4 | 534 | -229 |

## Recommandations

Utiliser la régression linéaire comme outil
d'aide à la prévision des ventes.

Renforcer les vérifications pour les événements
d'humour et les spectacles.

Surveiller les surestimations observées pour
le rap et les concerts pop.

## Limites

- Faibles effectifs par genre.
- Disponibilité des variables à trois mois
  à confirmer.
- Deux prédictions dépassent la capacité.
- Une MAE ne constitue pas un intervalle
  de prévision garanti.

## Références pédagogiques

- Cours de régression linéaire.
- TP de régression linéaire.
- Cours Evaluer un modèle.
- TP Analyse exploratoire.

Les méthodes de modélisation et d'évaluation
sont exclusivement issues des cours.

Le découpage chronologique est une adaptation
à la contrainte métier des trois mois.

## Exécution

Depuis la racine du dépôt :

python src/q3_q4_prevision.py

## Organisation

Code/ : copie du script officiel.
Q3_Prevision/ : analyse, résultats et figures Q3.
Q4_Evaluation/ : analyse, résultats et figures Q4.

Le script officiel reste dans src/.
Ce dossier regroupe les livrables pour faciliter
leur consultation.

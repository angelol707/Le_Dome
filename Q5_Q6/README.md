# Le Dôme — Questions 5 et 6

## Objectif

Savoir, dès l'achat du billet, si le spectateur
consommera au bar, et choisir les 3000 spectateurs
à cibler par soirée avec une offre.

## Question 5 — Consommation au bar

Méthode : régression logistique.

Variables explicatives :
- Zone, prix payé et délai d'achat
- Age et déjà venu ou non
- Genre, capacité, prix moyen et notoriété

Variable cible :
- Consomme au bar ou non

Résultats sur 198 billets de test :
- Exactitude : 0,899
- Exactitude de la référence : 0,899
- Non-consommateurs repérés : 0 sur 20

Le modèle ne repère aucun non-consommateur.
Ce qui se prévoit, c'est la consommation par zone :

| Zone | Billets | Consomment | Dépense moyenne |
|---|---:|---:|---:|
| Loge | 45 | 100 % | 28,23 € |
| Fosse | 193 | 91,7 % | 5,89 € |
| Gradin bas | 241 | 90,0 % | 5,78 € |
| Gradin haut | 207 | 84,5 % | 5,16 € |

## Question 6 — Ciblage de 3000 spectateurs

| Ciblage (104 billets du test) | Consomment | Offres perdues pour 3000 |
|---|---:|---:|
| Au hasard | 89,9 % | 303 |
| Classement du modèle | 92,3 % | 231 |
| Règle par zone | 93,1 % | 208 |

Pour une soirée moyenne, avec les taux des 686 billets :
242 offres perdues avec la règle par zone,
contre 315 au hasard.

## Recommandations

Dimensionner le stock du bar par zone plutôt que
de prévoir la consommation billet par billet.

Envoyer l'offre à toutes les loges, puis à la fosse
et au gradin bas, et au gradin haut en dernier.

Mesurer le gain au bar par un test sur quelques soirées.

## Limites

- Environ 7 billets par soirée dans l'échantillon.
- 20 non-consommateurs seulement dans le test.
- L'écart du gradin haut reste à confirmer.
- Les fichiers ne contiennent aucune offre passée :
  aucun gain en euros n'est démontré.

## Références pédagogiques

- TP de régression linéaire (étapes 1, 2, 3 et 6).
- TP Analyse exploratoire.

Le partage stratifié est une adaptation : il garde
la même part de non-consommateurs dans les deux jeux.

## Exécution

Depuis la racine du dépôt :

python src/q5_q6_consommation_bar.py

## Organisation

Code/ : copie du script officiel.
Q5_Consommation/ : analyse, résultats et figures Q5.
Q6_Ciblage/ : analyse, résultats et figures Q6.

Le script officiel reste dans src/.
Ce dossier regroupe les livrables pour faciliter
leur consultation.

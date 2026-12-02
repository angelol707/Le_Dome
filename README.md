# Le_Dome
## Q2 — Une hausse de 10 % du prix changerait-elle les ventes ?

**Question métier.** Le comité affirme qu'augmenter le prix moyen de 10 %
ne changerait rien aux ventes. Les données permettent-elles de le soutenir ?

**Méthode.** Analyse exploratoire (cours Analyse exploratoire p. 8-16), puis
régression linéaire multiple `LinearRegression` du taux de remplissage
(cours Régression p. 9-10 et 19), évaluée par validation croisée à 5 tours
(cours Évaluer un modèle p. 25 et 27-28). La cible est le taux de remplissage,
pour comparer des salles de capacités différentes. Les variables sont le prix
moyen, la notoriété, la capacité et le genre. La régression convient car la
cible est numérique et le coefficient du prix se lit directement :
« +1 € de prix, x points de remplissage ».

**Exploration.** 92 événements exploitables. Le prix va de 18 à 137 €
(médiane 72 €). Le remplissage passe de 69 % pour le quart le moins cher
à 51-55 % pour les deux quarts les plus chers, et la corrélation
prix / remplissage vaut -0,29. Mais le sport est à la fois le genre le moins cher (41 € contre 74 à
81 €) et le mieux rempli (68 %) : le prix seul mélange l'effet du prix et
celui du genre.

**Régression.** Seul, le prix vaut -0,21 point de remplissage par euro.
À côté de la notoriété, de la capacité et du genre, il tombe à **-0,11 point
par euro** : comme dans le cours (p. 19), un coefficient n'a de sens qu'en
présence des autres variables. Sans les 6 événements complets, dont la
demande est plafonnée par la capacité (cours p. 16), il vaut -0,09.

**Évaluation (validation croisée, 5 tours).**

| Modèle | MAE (points) | RMSE (points) | R² |
|---|---:|---:|---:|
| Avec le prix | 9,3 ± 1,4 | 11,7 ± 1,5 | 0,57 |
| Sans le prix | 9,3 ± 1,0 | 11,8 ± 0,9 | 0,59 |
| Moyenne de référence | 16,4 ± 2,5 | 20,1 ± 2,6 | -0,12 |

- Le coefficient du prix est **négatif aux 5 tours** : de -0,09 à -0,17 point
  par euro. L'effet va toujours dans le même sens.
- Retirer le prix ne change pas l'erreur : le prix n'améliore pas la
  prévision du remplissage, contrairement à la notoriété et au genre.
- Les résidus ne dessinent ni courbe ni entonnoir (cours p. 18).

**Traduction d'une hausse de 10 %** (environ +7 € par billet) :
entre -70 et -129 billets par événement, soit **-1,2 % à -2,3 % des ventes**
(-88 billets, -1,5 % avec l'effet moyen). Après la hausse, 4 % des événements
dépasseraient le prix le plus haut observé : pour eux, le modèle sort de son
domaine (cours p. 10).

**Réponse au comité.** L'affirmation est fausse sur le principe : chaque
modèle trouve qu'un prix plus élevé s'accompagne d'un remplissage plus faible.
Elle est presque vraie en pratique : l'effet est d'environ 1,5 % des billets,
trop faible pour améliorer la prévision des ventes.

**Limites.** 92 événements seulement. Données observées et non
expérimentation tarifaire : c'est une association, pas un effet causal.
Écart non expliqué entre les ventes totales (532 000) et les
180 000 entrées annoncées.

Code : `src/q2/` (lancement : `python -m src.q2.main`) ; tests : `tests/test_q2_*.py`.
Figures : `results/figures/q2_*.png` ; chiffres : `results/metrics/q2_*`.

## Q3 — Prevision des ventes

Methode : regression Ridge du taux de remplissage,
converti ensuite en nombre de billets.

La regularisation limite la complexite du modele.
La validation chronologique respecte un horizon
de prevision de trois mois.

Resultats sur 37 evenements :
- MAE : 949 billets.
- RMSE : 1124 billets.
- MAE du modele naif : 1678 billets.
- Reduction de l'erreur : 43,4 %.

Recommandation : utiliser le modele pour preparer
les estimations commerciales communiquees aux producteurs.

Limites : faible volume de donnees et disponibilite
des variables a trois mois non demontree.

## Q4 — Fiabilite par genre

Methode : analyse des erreurs absolues et signees
des predictions chronologiques.

MAE par genre :
- Sport : 1281 billets.
- Spectacle : 1228 billets.
- Humour : 1054 billets.
- Rock : 964 billets.
- Concert pop : 675 billets.
- Rap : 583 billets.

Le sport presente une surestimation moyenne
de 966 billets.

Recommandation : renforcer les controles sur les
previsions sportives et les spectacles.

Limite : les effectifs par genre sont faibles.
Une erreur moyenne ne constitue pas un intervalle
de prevision garanti.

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

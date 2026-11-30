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

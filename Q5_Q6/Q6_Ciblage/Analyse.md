## Q6 — Ciblage de 3000 spectateurs par soirée

**Méthode.** Sur les mêmes 198 billets de test, sans réentraîner le modèle,
classer les billets par probabilité prédite (`predict_proba`) et cibler les
mieux classés. Une soirée compte 5726 spectateurs en moyenne : 3000 offres
couvrent 52 % du public, soit 104 billets du test. Une offre envoyée à un
non-consommateur est perdue : le critère est la part de consommateurs parmi
les ciblés (précision), traduite en offres perdues pour 3000 envoyées. Le
classement du modèle est comparé à un envoi au hasard et à une règle par
zone, dont l'ordre vient des taux de l'apprentissage (comparaisons par groupe
du TP d'analyse exploratoire).

| Ciblage (104 billets du test) | Consomment | Offres perdues pour 3000 |
|---|---:|---:|
| Au hasard | 89,9 % | 303 |
| Classement du modèle | 92,3 % | 231 |
| Règle par zone | 93,1 % | 208 |

Le modèle place en tête 100 % des billets en loge, 71 % de la fosse, 53 % du
gradin bas et 25 % du gradin haut. La règle par zone, plus simple, fait aussi
bien sur ce test : les autres variables n'améliorent pas le classement.

**Recommandation.** Envoyer l'offre à toutes les loges, puis à la fosse et au
gradin bas sans distinction, et ne servir le gradin haut qu'en dernier. Pour
une soirée moyenne : les 376 spectateurs des loges, puis 2624 des 3623
spectateurs de la fosse et du gradin bas. Avec les taux des 686 billets, cette
règle donne 242 offres perdues contre 315 au hasard. Retenir ce gain prudent
d'environ 70 offres par soirée plutôt que celui du test, qui repose sur 104
billets. Les ciblés dépensent déjà 25900 € au bar sur 40637 € par soirée, mais
les fichiers ne contiennent aucune offre passée : aucun gain en euros n'est
démontré, il faut le mesurer par un test sur quelques soirées. Piste : 96 % des
spectateurs arrivés plus d'une heure avant le début consomment, contre 72 % de
ceux arrivés après ; l'heure d'arrivée peut servir si l'offre part au contrôle
d'accès.

Exécution depuis la racine du dépôt : `python src/q5_q6_consommation_bar.py`.

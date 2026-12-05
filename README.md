# Le_Dome
## Q1 — Quels facteurs influencent le taux de remplissage ?

**Question métier.** Identifier les variables qui expliquent le mieux
pourquoi certains événements remplissent mieux la salle que d'autres.

**Méthode.** Analyse exploratoire des corrélations, puis arbre de décision
(`DecisionTreeClassifier`) et régression logistique (`LogisticRegression`)
évalués par validation croisée à 5 tours stratifiée. La cible est une
classification en trois classes : Faible (< 55 %), Moyen (55–75 %), Élevé
(> 75 %). Les variables sont la notoriété de l'artiste, le genre, le jour
de la semaine, la capacité et le prix moyen.

**Exploration.** 92 événements exploitables. La notoriété est corrélée
positivement au taux de remplissage. Le vendredi et le samedi affichent
les volumes de billets les plus élevés. Le sport présente le meilleur
taux de remplissage moyen malgré un prix plus bas.

**Comparaison des modèles (validation croisée, 5 tours).**

| Modèle | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 0,70 | 0,72 | 0,70 | 0,69 |
| Random Forest | 0,70 | 0,69 | 0,70 | 0,68 |
| Decision Tree | 0,59 | 0,63 | 0,59 | 0,59 |
| KNN | 0,58 | 0,60 | 0,58 | 0,56 |

**Résultat.** La notoriété de l'artiste est la variable la plus influente,
suivie du genre et du jour de la semaine. La régression logistique obtient
le meilleur F1 (0,69) et est retenue comme modèle final.

**Recommandation.** Utiliser le script `modelprediction.py` pour simuler
le taux de remplissage, les revenus bar estimés et le dispositif d'accueil
recommandé pour tout nouvel événement.

Code : `modelprediction.py` (lancement : `python modelprediction.py`).
Notebook : `reponse_question.ipynb`.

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

## Q5 — Consommation au bar à l'achat du billet

**Question métier.** Savoir, dès l'achat du billet, si le spectateur consommera
au bar : cela fixe ce que le partenaire stocke et où il l'installe.

**Méthode.** Régression logistique (`LogisticRegression`), en suivant les
étapes 1, 2, 3 et 6 du TP de régression. La cible est `consomme_bar`
(1 si `conso_bar_eur` > 0) ; les entrées sont `zone`, `prix_paye_eur`,
`achat_jours_avant`, `age`, `deja_venu`, `genre`, `capacite`,
`prix_moyen_eur` et `notoriete_artiste`. Elles sont toutes connues à l'achat.
L'heure d'arrivée est écartée car elle n'est connue que le soir même, le
retour la saison suivante car il est futur, les jours car leur fiabilité est
incertaine (comme en Q3). La régression logistique convient car la cible est
binaire, les coefficients sont interprétables et elle donne une probabilité
par billet, réutilisée en Q6. Le modèle de référence prédit la moyenne
d'apprentissage : « consomme » pour tout le monde.

**Préparation et validation.** 686 billets à consommation connue sur 700
nettoyés : les 14 consommations inconnues ne sont pas comptées comme nulles.
657 billets sont complets (âge ou notoriété manquants pour les 29 autres).
Partage aléatoire 70/30 comme dans le TP : 459 billets d'apprentissage et 198
de test. Adaptation : le partage est stratifié pour garder la même part de
non-consommateurs des deux côtés. Les variables sont centrées-réduites pour
comparer les coefficients. Le modèle est jugé sur le test par son exactitude
et sa matrice de confusion, face à la référence.

| Jeu | Exactitude | Non-consommateurs repérés |
|---|---:|---:|
| Apprentissage | 0,898 | 0 sur 47 |
| Test | 0,899 | 0 sur 20 |
| Référence « tout le monde consomme » (test) | 0,899 | 0 sur 20 |

Le modèle ne fait pas mieux que la référence : il annonce « consomme » pour
tous les billets et ne repère aucun non-consommateur. Une exactitude de 90 %
ne prouve rien ici, puisque 89,5 % des spectateurs consomment.

Ce qui se prévoit, c'est la consommation par zone (686 billets, comparaisons
par groupe du TP d'analyse exploratoire) :

| Zone | Billets | Consomment | Dépense moyenne | Part du public | Part des dépenses |
|---|---:|---:|---:|---:|---:|
| Loge | 45 | 100 % | 28,23 € | 6,6 % | 26,1 % |
| Fosse | 193 | 91,7 % | 5,89 € | 28,1 % | 23,3 % |
| Gradin bas | 241 | 90,0 % | 5,78 € | 35,1 % | 28,6 % |
| Gradin haut | 207 | 84,5 % | 5,16 € | 30,2 % | 21,9 % |

Les deux coefficients les plus forts du modèle sont ceux des zones : loge
(+0,59) et gradin haut (-0,41), la fosse servant de point de comparaison.

**Recommandation.** Ne pas chercher à prévoir qui consommera billet par billet.
Dimensionner le stock par zone à partir des billets vendus : environ 7 € par
spectateur, et un quart des dépenses au niveau des loges, qui ne représentent
que 6,6 % du public. Les 45 billets en loge ont tous consommé ; l'écart du
gradin haut repose sur 207 billets et reste à confirmer. L'échantillon compte
environ 7 billets par soirée : sa représentativité n'est pas démontrée.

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

## Q7 — Segmentation des spectateurs

### Méthode retenue et justification

**Préparation des données :**

Suppression de 120 doublons sur les 820 lignes réduisant la base réelle à 700 billets. Imputation des valeurs manquantes sur la médiane et centrage-réduction des 5 variables comportementales continues (`prix_paye_eur`, `achat_jours_avant`, `arrivee_min_avant`, `conso_bar_eur`, `age`). Les variables qualitatives (`zone`, `deja_venu`, `revient_saison_suivante`) sont gardées en variables illustratives pour éviter qu’un découpage géographique par zone ne masque les comportements d’achat.

**Algorithme :**

Clustering non supervisé K-Means. L’absence d’étiquette de groupe impose une approche non supervisée et K-Means permet d’isoler des profils types directement interprétables sur des données standardisées.

**Choix du nombre de groupes (k = 4) :**

L’analyse de la courbe du coude et du coeff de silhouette (maximum local à 0.187 pour k = 4) fait ressortir quatre types de public distincts :

| Profil de public | Part des billets | Prix moyen billet | Délai d'achat | Arrivée avant début | Dépense bar | Âge moyen | Fidélité (revient N+1) | Zone principale |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. Dernière minute / Plein tarif | 42,4 % (297) | 78,20 € | 30,7 j | 22,9 min | 4,55 € | 32,7 ans | 57,6 % | Gradin bas / haut |
| 2. Public familial / Ponctuel | 32,7 % (229) | 61,08 € | 29,1 j | 59,9 min | 7,10 € | 37,2 ans | 60,7 % | Gradin bas / fosse |
| 3. Fans anticipés | 18,3 % (128) | 67,00 € | 93,0 j | 40,1 min | 5,35 € | 33,8 ans | 58,6 % | Toutes zones (hors loge) |
| 4. VIP / Loges & Bar | 6,6 % (46) | 66,03 € | 35,6 j | 38,6 min | 27,98 € | 35,0 ans | 71,7 % | Loge (97,8 %) |

1. Les acheteurs de dernière minute : jeune (32,7 ans en moyenne), achète tard au prix fort (78,20 €), arrive peu avant le début (23 minutes) et ne consomme quasiment pas au bar.
2. Le public familial et ponctuel : le segment le plus âgé (37,2 ans), sensible au tarif (61,08 €), très prévoyant le jour J (arrive 1 h en avance) et fidèle (60,7 %).
3. Les fans anticipés : des spectateurs qui réservent trois mois avant la séance (93 jours), dès l'ouverture des ventes, à un tarif intermédiaire (67,00 €).
4. Les VIP des loges : un public restreint placé en loge à 97,8 %, qui dépense 4 à 6 fois plus au bar que le reste de la salle (27,98 €) et revient le plus souvent la saison suivante (71,7 %).

## Q8 — Leviers commerciaux et moteur de la billetterie

### 1. Quel levier pour chaque profil ?

- **Dernière minute / Plein tarif — Rien** : ce segment achète déjà au tarif maximum (78,20 €) sans incitation et ne compense pas au bar (4,55 €). Lui offrir une remise dégraderait directement la marge.
- **Public familial / Ponctuel — Offre famille** : segment le plus sensible au prix (61,08 €) et le plus âgé (37,2 ans), qui vient tôt sur site. Un pack famille sécurise ce gros volume de spectateurs et soutient une consommation bar correcte (7,10 €).
- **Fans anticipés — Avant-première** : réservant en moyenne 93 jours à l'avance, ce groupe est idéal pour amorcer le remplissage dès l'ouverture de la billetterie et sécuriser la trésorerie.
- **VIP / Loges & Bar — Abonnement** : avec le meilleur taux de rétention (71,7 %) et 26,0 % du chiffre d'affaires bar généré par seulement 6,6 % du public, l'enjeu est de verrouiller leur récurrence avec un abonnement ou une carte privilège.

### 2. Lequel fait vivre la billetterie ?

- **Le segment « Dernière minute / Plein tarif »** : en croisant l'effectif et le panier moyen, il génère à lui seul 47,6 % du chiffre d'affaires billetterie (23 225 € sur 48 825 €), devant le public familial (28,7 %), les fans anticipés (17,6 %) et les VIP (6,2 %).
- **En synthèse économique** : la billetterie vit grâce aux acheteurs plein tarif de dernière minute, tandis que la restauration vit en grande partie grâce aux VIP des loges (qui pèsent 26,0 % des recettes bar malgré leur faible effectif).

### 3. Choix du modèle et comparaison

Choix de modèle : régression linéaire car on essaye de prédire un comportement.

On a aussi testé KNN, mais pour classifier nous avons utilisé une régression logistique car c’est le plus pertinent :

| Modèle | Accuracy | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: |
| Decision Tree | 0.59 | 0.63 | 0.59 | 0.59 |
| Logistic Regression | **0.70** | **0.72** | **0.70** | **0.69** |
| Random Forest | 0.70 | 0.69 | 0.70 | 0.68 |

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

# Le bar du Dôme : qui consommera, et qui cibler

Synthèse des questions 5 et 6, sans code. Les chiffres viennent des 686 billets
dont la consommation au bar est connue.

## L'essentiel

- **Neuf spectateurs sur dix consomment au bar** (89,5 %), pour environ 7 € par
  spectateur.
- **À l'achat du billet, on ne sait pas dire qui ne consommera pas.** Ce qui se
  prévoit, c'est la consommation par zone : les loges consomment toutes et
  dépensent cinq fois plus que les autres.
- **Pour 3 000 offres par soirée : toutes les loges, puis la fosse et le gradin
  bas, le gradin haut en dernier.** Cette règle évite environ 70 offres perdues
  par soirée sur 315.

## Question 5 — À l'achat du billet, peut-on savoir si le spectateur consommera ?

**Pour les loges, oui : elles consomment toutes. Pour les autres zones, on ne
sait pas dire qui ne consommera pas, et cela ne gêne pas le partenaire : ce qui
se prévoit, c'est le volume par zone.**

![Consommation au bar par zone](../results/figures/q5_consommation_zones.png)

| Zone | Billets | Consomment | Dépense moyenne par spectateur |
|---|---:|---:|---:|
| Loge | 45 | 100 % | 28,23 € |
| Fosse | 193 | 91,7 % | 5,89 € |
| Gradin bas | 241 | 90,0 % | 5,78 € |
| Gradin haut | 207 | 84,5 % | 5,16 € |

La dépense moyenne compte aussi ceux qui ne consomment pas. Les 45 billets en
loge ont tous consommé. L'écart du gradin haut repose sur 207 billets : c'est
une tendance, à confirmer.

Nous avons ensuite entraîné un modèle sur tout ce que l'on connaît d'un
acheteur au moment où il prend son billet : zone, prix payé, délai d'achat,
âge, déjà venu ou non, genre du spectacle, taille de la salle, prix moyen et
notoriété de l'artiste.

![Matrice de confusion sur le test](../results/figures/q5_matrice_confusion.png)

Sur les 198 billets mis de côté pour le vérifier, le modèle annonce
« consomme » pour tout le monde. Il a raison 9 fois sur 10 (89,9 %), exactement
comme si l'on répondait « tout le monde consomme » sans modèle, et il ne repère
aucun des 20 spectateurs qui n'ont pas consommé.

### Ce que le partenaire stocke, et où

Le volume se prévoit à partir du nombre de billets vendus dans chaque zone.
Pour une soirée moyenne de 5 726 spectateurs :

| Zone | Spectateurs | Dépense par spectateur | Recettes du bar |
|---|---:|---:|---:|
| Loge | 376 | 28,23 € | 10 605 € |
| Fosse | 1 611 | 5,89 € | 9 482 € |
| Gradin bas | 2 012 | 5,78 € | 11 630 € |
| Gradin haut | 1 728 | 5,16 € | 8 919 € |
| **Ensemble** | **5 726** | **7,10 €** | **40 637 €** |

Les totaux diffèrent d'une unité de la somme des lignes à cause des arrondis.

Les loges représentent 6,6 % du public et 26,1 % des dépenses au bar : un quart
du stock et un point de service leur reviennent. Le reste se répartit à peu
près comme le public.

## Question 6 — Qui cibler avec 3 000 offres par soirée ?

**Toutes les loges, puis la fosse et le gradin bas. Le gradin haut seulement
s'il reste des offres.**

Lors d'une soirée moyenne, 3 000 offres couvrent 52 % du public. Nous avons
demandé au modèle de classer les 198 billets de test, du spectateur le plus
susceptible de consommer au moins susceptible, et regardé qui il place dans
cette première moitié.

![Zones des spectateurs ciblés](../results/figures/q6_cibles_par_zone.png)

Il retient toutes les loges, 71 % de la fosse, 53 % du gradin bas et 25 % du
gradin haut. Une règle simple fait aussi bien : les loges d'abord, puis la
fosse et le gradin bas sans distinction, le gradin haut en dernier.

![Offres perdues selon le ciblage](../results/figures/q6_offres_perdues.png)

| Ciblage | Consommateurs parmi les ciblés | Offres perdues pour 3 000 |
|---|---:|---:|
| Au hasard | 89,9 % | 303 |
| Classement du modèle | 92,3 % | 231 |
| Règle par zone | 93,1 % | 208 |

Ces chiffres reposent sur 104 billets seulement. Calculée sur les 686 billets,
la règle par zone donne 242 offres perdues contre 315 au hasard : c'est le gain
à retenir, environ 70 offres perdues de moins par soirée.

Pour une soirée moyenne, la règle sert les 376 spectateurs des loges, puis
2 624 des 3 623 spectateurs de la fosse et du gradin bas, tirés au sort car
rien ne distingue ces deux zones. Le gradin haut n'en reçoit aucune.

### Le gain attendu au bar

Les fichiers ne contiennent aucune offre passée. Ils disent à qui ne pas
envoyer l'offre, pas ce qu'elle rapporte.

Ce que l'on sait : les 3 000 spectateurs ciblés dépensent déjà 25 900 € au bar
par soirée moyenne, sur 40 600 €. Chaque point de dépense gagné chez eux vaut
donc environ 260 € par soirée. Une offre qui augmenterait leur dépense de 10 %
rapporterait 2 600 € par soirée : c'est une hypothèse, pas une mesure.

Pour la vérifier, envoyer l'offre pendant quelques soirées à la moitié des
ciblés, tirée au sort, et comparer la dépense des deux moitiés.

### Une piste pour faire mieux : l'heure d'arrivée

96 % des 127 spectateurs arrivés plus d'une heure avant le début consomment,
contre 72 % des 29 arrivés après le début. L'heure d'arrivée n'est connue que
le soir même : elle est inutilisable à l'achat, mais utile si l'offre peut
partir au contrôle d'accès.

## Limites

- L'échantillon compte 700 billets pour plus de 530 000 vendus, soit environ
  7 par soirée. Sa représentativité n'est pas démontrée.
- Le test compte 198 billets, dont 20 non-consommateurs : les écarts entre
  ciblages reposent sur peu de billets.
- 45 billets en loge et 207 en gradin haut : l'écart des loges est net, celui
  du gradin haut reste à confirmer.
- Le contexte annonce 180 000 entrées par saison alors que les fichiers en
  totalisent 532 521. Les volumes par soirée donnés ici reposent sur les
  fichiers.
- 14 billets sans consommation connue ont été écartés, et non comptés comme
  des non-consommateurs.
- Le lien entre heure d'arrivée et consommation est une association. Rien ne
  prouve que faire arriver les gens plus tôt les ferait consommer davantage.

## Méthode

- **Ce que l'on prédit** : le fait de consommer au bar (dépense supérieure à
  zéro).
- **Avec quoi** : uniquement ce qui est connu à l'achat. L'heure d'arrivée, le
  retour la saison suivante, les ventes finales et le jour sont exclus.
- **Modèle** : régression logistique.
- **Validation** : 70 % des billets pour apprendre, 30 % mis de côté pour
  vérifier.
- **Critère** : l'exactitude, comparée à celle d'une référence « tout le monde
  consomme », la matrice de confusion, puis la part de consommateurs parmi les
  ciblés.
- **Ciblage** : classement par probabilité de consommer, ramené à une règle
  par zone.

Tableaux : `results/metrics/q5_*.csv` et `q6_*.csv`.

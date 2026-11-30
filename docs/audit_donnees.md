# Audit de la qualité des données

## Données initiales

- Dome_evenements.csv : 98 lignes, 8 variables.
- Dome_billets.csv : 820 lignes, 12 variables.

## Décisions de nettoyage

| Anomalie | Nombre | Décision et justification |
|---|---:|---|
| Doublons événements | 2 | Suppression pour éviter les doubles comptages. |
| Doublons billets | 120 | Suppression pour éviter la surreprésentation de certains billets. |
| Jours incohérents | 79 | Recalcul depuis la date, sous hypothèse que celle-ci est fiable. |
| Notoriété manquante | 2 | Conservation et traitement selon la méthode utilisée. |
| Consommation manquante | 14 | Conservation sans assimilation à une consommation nulle. |
| Age manquant | 14 | Conservation et imputation éventuelle selon le modèle. |
| Ventes nulles incohérentes | 3 | Ventes considérées comme inconnues car des billets existent. |
| Billets gratuits | 3 | Conservation car une invitation est possible. |
| Arrivées tardives | 30 | Conservation car une arrivée après le début est possible. |

Les valeurs manquantes sont comptabilisées après déduplication.

## Limites

- Les données totalisent 532521 billets vendus contre
  environ 180000 entrées annoncées dans le contexte.
- La représentativité de l'échantillon de billets
  n'est pas démontrée.
- La fiabilité des dates et les unités doivent être confirmées.
- Les fichiers bruts sont conservés sans modification.

## Résultat attendu

- 96 événements uniques.
- 700 billets uniques.
- 93 événements avec des ventes exploitables.
- 686 billets avec une consommation connue.

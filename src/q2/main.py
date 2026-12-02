"""Q2 — Une hausse de 10 % du prix moyen changerait-elle les ventes ?

Lancement depuis la racine du projet :
    python -m src.q2.main
"""
from src.q2.donnees import ROOT, charger_evenements, preparer_donnees
from src.q2.evaluation import (
    comparer_modeles,
    figure_coef_par_tour,
    figure_residus,
    resume_coef_prix,
    validation_croisee,
)
from src.q2.exploration import (
    comparer_par_genre,
    figure_boite_prix,
    figure_prix_remplissage,
    figure_tranches,
    matrice_correlation,
    remplissage_par_tranche_prix,
    sept_nombres,
)
from src.q2.regression import (
    CIBLE,
    VARIABLES_MULTIPLE,
    ajuster,
    comparer_avec_sans_complets,
    comparer_simple_multiple,
    construire_X,
)
from src.q2.simulation import figure_impact, impact_hausse_prix, part_hors_domaine

METRICS = ROOT / "results" / "metrics"
FIGURES = ROOT / "results" / "figures"


def titre(texte):
    print(f"\n=== {texte} ===")


def main():
    METRICS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    df = preparer_donnees(charger_evenements())
    print(f"{len(df)} evenements analyses, dont {int(df['complet'].sum())} complets")

    titre("1. Analyse exploratoire")
    prix = sept_nombres(df)
    tranches = remplissage_par_tranche_prix(df)
    genres = comparer_par_genre(df)
    corr = matrice_correlation(df)
    print(prix.round(2).to_string())
    print(tranches.round(3))
    print(genres.round(2))
    print(corr.round(2))
    prix.to_csv(METRICS / "q2_sept_nombres_prix.csv")
    tranches.to_csv(METRICS / "q2_remplissage_par_tranche_prix.csv")
    genres.to_csv(METRICS / "q2_prix_par_genre.csv")
    corr.to_csv(METRICS / "q2_correlations.csv")
    figure_boite_prix(df, FIGURES / "q2_boite_prix.png")
    figure_prix_remplissage(df, FIGURES / "q2_prix_remplissage.png")
    figure_tranches(tranches, FIGURES / "q2_remplissage_par_tranche_prix.png")

    titre("2. Regression simple puis multiple")
    simple_multiple = comparer_simple_multiple(df)
    complets = comparer_avec_sans_complets(df)
    print(simple_multiple.round(5).to_string(index=False))
    print(complets.round(5).to_string(index=False))
    simple_multiple.to_csv(METRICS / "q2_simple_multiple.csv", index=False)
    complets.to_csv(METRICS / "q2_avec_sans_complets.csv", index=False)

    titre("3. Validation croisee (5 tours)")
    tours = validation_croisee(df)
    resume = resume_coef_prix(tours)
    modeles = comparer_modeles(df)
    print(tours.round(5).to_string(index=False))
    print({k: round(v, 5) for k, v in resume.items()})
    print(modeles.round(4).to_string(index=False))
    tours.to_csv(METRICS / "q2_validation_croisee.csv", index=False)
    modeles.to_csv(METRICS / "q2_avec_sans_prix.csv", index=False)
    figure_coef_par_tour(tours, FIGURES / "q2_coef_prix_par_tour.png")

    modele, _ = ajuster(df, VARIABLES_MULTIPLE)
    figure_residus(
        modele, construire_X(df, VARIABLES_MULTIPLE), df[CIBLE],
        FIGURES / "q2_residus.png",
    )

    titre("4. Traduction : +10 % de prix")
    impact = impact_hausse_prix(df, resume, hausse=0.10)
    print(impact.round(2).to_string(index=False))
    print(f"Part des evenements hors domaine apres +10 % : {part_hors_domaine(df):.1%}")
    impact.to_csv(METRICS / "q2_impact_hausse_10pct.csv", index=False)
    figure_impact(impact, FIGURES / "q2_impact_hausse_10pct.png")

    print("\nQ2 terminee.")


if __name__ == "__main__":
    main()

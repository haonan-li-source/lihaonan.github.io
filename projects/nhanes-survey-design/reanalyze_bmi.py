"""Reproduce the adult BMI estimate from NHANES 2013–2014 public XPT files."""

import argparse
import json

import pandas as pd


def estimate(demographics_file, body_measures_file, min_age=20, max_age=None):
    demographics = pd.read_sas(demographics_file, format="xport")
    body_measures = pd.read_sas(body_measures_file, format="xport")
    sample = demographics.merge(
        body_measures[["SEQN", "BMXBMI"]], on="SEQN", how="left", validate="one_to_one"
    )
    sample = sample.loc[sample["WTMEC2YR"] > 0].copy()
    domain = sample["RIDAGEYR"].ge(min_age) & sample["BMXBMI"].notna()
    if max_age is not None:
        domain &= sample["RIDAGEYR"].lt(max_age)
    weights = sample["WTMEC2YR"].where(domain, 0)
    bmi = sample["BMXBMI"].fillna(0)
    total_weight = weights.sum()
    mean = (weights * bmi).sum() / total_weight
    sample["linearized"] = weights * (bmi - mean) / total_weight

    # Keep zero contributions outside the requested domain in the PSU totals.
    psu_totals = sample.groupby(["SDMVSTRA", "SDMVPSU"])["linearized"].sum()
    by_stratum = psu_totals.groupby(level=0)
    sizes = by_stratum.size()
    if not sizes.eq(2).all() or len(sizes) != 15:
        raise ValueError("Expected the 15 paired strata of the 2013–2014 cycle.")
    standard_error = (sizes * by_stratum.var(ddof=1)).sum() ** 0.5
    # Two-sided 95% Student t critical value at 15 design degrees of freedom.
    margin = 2.131449545559323 * standard_error
    return {
        "observations": int(domain.sum()),
        "mean_bmi": float(mean),
        "standard_error": float(standard_error),
        "ci95": [float(mean - margin), float(mean + margin)],
        "design_df": int(len(psu_totals) - len(sizes)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demographics_file")
    parser.add_argument("body_measures_file")
    parser.add_argument("--by-age", action="store_true", help="Include adult age domains.")
    args = parser.parse_args()
    files = (args.demographics_file, args.body_measures_file)
    adult = estimate(*files)
    if args.by_age:
        adult["age_domains"] = {
            "20–39": estimate(*files, min_age=20, max_age=40),
            "40–59": estimate(*files, min_age=40, max_age=60),
            "60+": estimate(*files, min_age=60),
        }
    print(json.dumps(adult, indent=2))

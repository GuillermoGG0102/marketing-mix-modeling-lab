"""Repite el caso PyMC-Marketing y comprueba la geometría del muestreo."""
import argparse

import arviz as az
import numpy as np
import pandas as pd
from pymc_marketing.mmm import GeometricAdstock, LogisticSaturation, MMM
from pymc_extras.prior import Prior


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel")
    parser.add_argument("--regularizado", action="store_true")
    args = parser.parse_args()
    data = pd.read_csv(args.panel, parse_dates=["week"])
    data = data.loc[data.region.eq("Madrid")].sort_values("week")
    channels = ["search_spend", "social_spend", "tv_spend"]
    controls = ["price", "promo", "season", "trend"]
    x = data[["week", *channels, *controls]].copy()
    training = x[controls].iloc[:156]
    x[controls] = (x[controls] - training.mean()) / training.std(ddof=0)
    y = data["revenue"]
    if args.regularizado:
        saturation = LogisticSaturation(priors={
            "lam": Prior("Gamma", alpha=9, beta=3),
            "beta": Prior("HalfNormal", sigma=1),
        })
    else:
        saturation = LogisticSaturation()
    model = MMM(
        date_column="week", target_column="revenue",
        channel_columns=channels, control_columns=controls,
        adstock=GeometricAdstock(l_max=8, normalize=True),
        saturation=saturation,
    )
    inference = model.fit(
        x.iloc[:156], y.iloc[:156], chains=4, draws=1000, tune=1800,
        target_accept=.99 if args.regularizado else .97,
        cores=1, random_seed=42, progressbar=False,
    )
    posterior = inference["posterior"]
    names = ["adstock_alpha", "saturation_lam", "saturation_beta",
             "gamma_control", "intercept_contribution", "y_sigma"]
    stats = inference["sample_stats"]
    divergences = stats["diverging"].values
    print("Divergencias por cadena:", divergences.sum(axis=1).tolist(), flush=True)
    for name in names:
        values = posterior[name].values
        if divergences.any():
            lo, hi = np.quantile(values[~divergences], [.05,.95], axis=0)
            tail = ((values[divergences] < lo) | (values[divergences] > hi))
            print(name, "coordenadas en colas (5%–95%):", tail.sum(axis=0).tolist())
    summary = az.summary(inference, var_names=names, kind="diagnostics")
    print(summary[["r_hat", "ess_bulk", "ess_tail"]].to_string(), flush=True)
    pred = model.sample_posterior_predictive(
        x.iloc[156:208], include_last_observations=True,
        extend_idata=False, combined=False, random_seed=42, progressbar=False,
    )
    assert np.isfinite(pred["y"]).all()
    assert pred["y"].sizes["date"] == 52
    print("Dimensiones predictivas:", dict(pred["y"].sizes))


if __name__ == "__main__":
    main()

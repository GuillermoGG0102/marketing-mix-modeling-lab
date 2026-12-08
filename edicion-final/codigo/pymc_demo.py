"""PyMC-Marketing 1.5.0. --smoke comprueba el flujo con cadenas cortas."""
import argparse

import numpy as np
import pandas as pd
from pymc_marketing.mmm import GeometricAdstock, LogisticSaturation, MMM


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel")
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    data = pd.read_csv(args.panel, parse_dates=["week"])
    data = data.loc[data.region.eq("Madrid")].sort_values("week")
    channels = ["search_spend", "social_spend", "tv_spend"]
    controls = ["price", "promo", "season", "trend"]
    x = data[["week", *channels, *controls]].copy()
    x[controls] = x[controls].astype(float)
    y = data["revenue"]
    train_end = 52 if args.smoke else 156
    test_end = 60 if args.smoke else 208

    center = x[controls].iloc[:train_end].mean()
    scale = x[controls].iloc[:train_end].std(ddof=0)
    x[controls] = (x[controls] - center) / scale

    model = MMM(
        date_column="week",
        target_column="revenue",
        channel_columns=channels,
        control_columns=controls,
        adstock=GeometricAdstock(l_max=8, normalize=True),
        saturation=LogisticSaturation(),
    )
    inference = model.fit(
        x.iloc[:train_end], y.iloc[:train_end],
        chains=2 if args.smoke else 4,
        draws=80 if args.smoke else 1000,
        tune=300 if args.smoke else 1800,
        target_accept=.97, cores=1, random_seed=42, progressbar=False,
    )
    pred = model.sample_posterior_predictive(
        x.iloc[train_end:test_end], include_last_observations=True,
        extend_idata=False, combined=False, random_seed=42,
        progressbar=False,
    )
    assert np.isfinite(pred["y"]).all()
    assert pred["y"].sizes["date"] == test_end - train_end
    print("Prediccion", dict(pred["y"].sizes))
    print("Divergencias", int(inference.sample_stats["diverging"].sum().item()))
    print("Predicciones posteriores finitas en el bloque temporal.")


if __name__ == "__main__":
    main()

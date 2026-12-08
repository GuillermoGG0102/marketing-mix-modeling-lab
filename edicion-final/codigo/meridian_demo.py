"""Google Meridian 2.2.2. Por defecto valida entradas y toma muestras previas."""
import argparse

import numpy as np
import pandas as pd
from meridian.data import load
from meridian.model import model, spec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel")
    parser.add_argument("--posterior", action="store_true")
    args = parser.parse_args()
    data = pd.read_csv(args.panel).query("region == 'Madrid'")
    data = data.sort_values("week").iloc[:156].copy()
    channels = ["search", "social", "tv"]
    spend = [f"{c}_spend" for c in channels]
    media = [f"{c}_proxy" for c in channels]
    # Proxy didáctico. Sustituir por exposición observada para modelar medios.
    for exposure_col, spend_col in zip(media, spend):
        data[exposure_col] = data[spend_col]

    coordinates = load.CoordToColumns(
        time="week", kpi="revenue", controls=["price", "promo", "season"],
        media=media, media_spend=spend,
    )
    inputs = load.DataFrameDataLoader(
        df=data, coord_to_columns=coordinates, kpi_type="revenue",
        media_to_channel=dict(zip(media, channels)),
        media_spend_to_channel=dict(zip(spend, channels)),
    ).load()
    mmm = model.Meridian(input_data=inputs, model_spec=spec.ModelSpec(max_lag=8))
    mmm.sample_prior(200, seed=42)
    prior = mmm.inference_data.prior
    assert prior.sizes["draw"] == 200
    assert all(np.isfinite(v.to_numpy()).all() for v in prior.data_vars.values())
    print("Muestras previas:", dict(prior.sizes))
    if args.posterior:
        mmm.sample_posterior(n_chains=4, n_adapt=1000, n_burnin=500,
                             n_keep=1000, seed=42)
        print(mmm.inference_data.posterior.sizes)


if __name__ == "__main__":
    main()

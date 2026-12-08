"""Diagnóstico temporal y errores HAC con curvas fijas del caso ilustrativo."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_ljungbox

from laboratorio import ROOT, CHANNELS, CONTROLS, adstock, response


def main():
    panel = pd.read_csv(ROOT / "datasets/mmm_weekly.csv")
    data = panel.loc[panel.region.eq("Madrid")].sort_values("week")
    y = data.revenue.to_numpy()
    spend = data[CHANNELS].to_numpy()
    calibration = [(0.25, 18000), (0.50, 15000), (0.70, 22000)]
    media = np.column_stack([
        response(adstock(spend[:, j], alpha), half)
        for j, (alpha, half) in enumerate(calibration)
    ])
    x = sm.add_constant(np.column_stack([data[CONTROLS].to_numpy(), media]))
    for stop in (78, 104, 130):
        fitted = sm.OLS(y[:stop], x[:stop]).fit()
        window = slice(stop, stop+26)
        error = y[window] - fitted.predict(x[window])
        print(f"Origen {stop}: MAE {np.abs(error).mean():.2f}")
    fitted = sm.OLS(y[:156], x[:156]).fit()
    hac = fitted.get_robustcov_results(cov_type="HAC", maxlags=4)
    print(pd.DataFrame({"OLS": fitted.bse, "HAC": hac.bse},
                       index=["intercepto", *CONTROLS, *CHANNELS]).round(2))
    print(acorr_ljungbox(fitted.resid, lags=[4, 8], return_df=True))
    print(f"MAE test: {np.abs(y[156:] - fitted.predict(x[156:])).mean():.2f}")


if __name__ == "__main__":
    main()

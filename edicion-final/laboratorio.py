"""MMM de referencia. Los parámetros se seleccionan sin acceder a test."""
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent
CHANNELS = ["search_spend", "social_spend", "tv_spend"]
CONTROLS = ["price", "promo", "season", "trend"]


def adstock(spend, retention):
    result = np.empty(len(spend))
    previous = 0.0
    for i, current in enumerate(spend):
        previous = current + retention * previous
        result[i] = previous
    return result


def response(stock, half):
    return stock / (half + stock)


def main():
    panel = pd.read_csv(ROOT / "datasets/mmm_weekly.csv", parse_dates=["week"])
    data = panel.loc[panel.region.eq("Madrid")].sort_values("week")
    assert len(data) == 208
    assert data.week.diff().iloc[1:].eq(pd.Timedelta(weeks=1)).all()
    assert np.isfinite(data[CHANNELS + CONTROLS + ["revenue"]]).all().all()
    assert data[CHANNELS].ge(0).all().all()

    spend = data[CHANNELS].to_numpy()
    controls = data[CONTROLS].to_numpy()
    outcome = data.revenue.to_numpy()
    mean, sd = controls[:104].mean(0), controls[:104].std(0)
    base = np.column_stack([np.ones(len(data)), (controls - mean) / sd])
    half = np.median(spend[:104], axis=0)

    def design(alpha):
        media = np.column_stack([
            response(adstock(spend[:, j], alpha[j]), half[j])
            for j in range(len(CHANNELS))
        ])
        return np.column_stack([base, media])

    def fit(matrix, end):
        return np.linalg.lstsq(matrix[:end], outcome[:end], rcond=None)[0]

    candidates = []
    for alpha in product([.2, .5, .8], repeat=3):
        matrix = design(alpha)
        validation = matrix[104:156] @ fit(matrix, 104)
        error = np.mean(np.abs(outcome[104:156] - validation))
        candidates.append((error, alpha))

    validation_mae, alpha = min(candidates)
    matrix = design(alpha)
    coefficients = fit(matrix, 156)
    test = slice(156, None)
    prediction = matrix[test] @ coefficients
    error = outcome[test] - prediction
    naive = np.mean(np.abs(outcome[test] - outcome[104:156]))
    baseline = base[test] @ coefficients[:base.shape[1]]
    media_coef = coefficients[-len(CHANNELS):]
    contribution = matrix[test, -len(CHANNELS):] * media_coef
    np.testing.assert_allclose(prediction, baseline + contribution.sum(1))
    print("Retenciones:", alpha)
    print(f"MAE validacion: {validation_mae:.2f}")
    print(f"MAE test: {np.abs(error).mean():.2f}")
    print(f"WAPE test: {np.abs(error).sum() / np.abs(outcome[test]).sum():.4%}")
    print(f"MAE test estacional ingenuo: {naive:.2f}")
    print("Contribuciones / gasto en test:",
          np.round(contribution.sum(0) / spend[test].sum(0), 3))

    # Escenario estacionario. El gasto semanal se mide aquí en miles de EUR.
    current = spend[:156].mean(0) / 1000
    effective_half = half * (1 - np.array(alpha)) / 1000
    if np.any(media_coef <= 0):
        raise ValueError("Revisar canal negativo antes de optimizar.")
    lower = np.maximum(.7 * current, spend[:156].min(0) / 1000)
    upper = np.minimum(1.3 * current, spend[:156].max(0) / 1000)

    def revenue(allocation):
        return media_coef @ response(allocation, effective_half)

    result = minimize(
        lambda allocation: -revenue(allocation) / 1000, current,
        method="SLSQP", bounds=list(zip(lower, upper)),
        constraints={"type": "eq", "fun": lambda x: x.sum() - current.sum()},
        options={"ftol": 1e-10},
    )
    assert result.success, result.message
    np.testing.assert_allclose(result.x.sum(), current.sum(), atol=1e-7)
    assert np.all(result.x >= lower - 1e-7)
    assert np.all(result.x <= upper + 1e-7)
    print("Gasto actual y escenario (miles EUR):")
    print(np.round(np.vstack([current, result.x]), 3))
    print(f"Ganancia semanal estacionaria modelada: {revenue(result.x)-revenue(current):.2f}")

    return data, prediction, baseline, contribution, current, result.x, effective_half, media_coef


if __name__ == "__main__":
    main()

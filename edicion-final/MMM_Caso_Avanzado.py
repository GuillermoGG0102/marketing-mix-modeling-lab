"""Compara predicción y recuperación de contribuciones en seis canales."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import lsq_linear

from laboratorio import adstock, response

ROOT = Path(__file__).resolve().parent / "datasets" / "advanced"
CHANNELS = ["search", "social", "tv", "tiktok", "crm", "ooh"]
CONTROLS = ["trend", "season", "promo", "price", "competitor_spend"]


def fit(include_confidence):
    panel = pd.read_csv(ROOT / "panel.csv").query('region == "Madrid"')
    truth = pd.read_csv(ROOT / "truth.csv").query('region == "Madrid"')
    panel = panel.sort_values("week")
    truth = truth.sort_values("week")
    np.testing.assert_array_equal(panel.week, truth.week)
    revenue = panel.revenue.to_numpy()
    cols = CONTROLS + (["confidence"] if include_confidence else [])
    controls = panel[cols].to_numpy()
    controls = (controls - controls[:104].mean(0)) / controls[:104].std(0)
    base = np.column_stack([np.ones(len(panel)), controls])

    options = []
    for channel in CHANNELS:
        spend = panel[f"{channel}_spend"].to_numpy()
        median = np.median(spend[:104])
        profiles = []
        for alpha in [.1, .4, .7, .9]:
            stock = adstock(spend, alpha)
            for half in [median*.5, median, median*2]:
                profiles.append((alpha, half, response(stock, half)))
        options.append(profiles)

    lower = np.r_[np.full(base.shape[1], -np.inf), np.zeros(len(CHANNELS))]

    def evaluate(indices, stop=104):
        media = [profiles[i][2] for profiles, i in zip(options, indices)]
        x = np.column_stack([base, *media])
        result = lsq_linear(x[:stop], revenue[:stop], bounds=(lower, np.inf))
        assert result.success, result.message
        return np.mean(np.abs(x[104:156] @ result.x - revenue[104:156])), x, result.x

    indices = [4]*len(CHANNELS)
    for _ in range(3):
        for j in range(len(CHANNELS)):
            scores = [
                evaluate(indices[:j] + [i] + indices[j+1:])[0]
                for i in range(len(options[j]))
            ]
            indices[j] = int(np.argmin(scores))

    validation_mae, _, _ = evaluate(indices)
    _, design, beta = evaluate(indices, stop=156)
    prediction = design[156:] @ beta
    count = len(CHANNELS)
    estimated = design[156:, -count:] * beta[-count:]
    actual = truth[CHANNELS].to_numpy()[156:]
    return {
        "confidence": include_confidence,
        "validation_mae": float(validation_mae),
        "test_mae": float(np.mean(np.abs(prediction-revenue[156:]))),
        "contribution_mae": float(np.mean(np.abs(estimated-actual))),
        "estimated": estimated.sum(0),
        "actual": actual.sum(0),
        "parameters": [(alpha, float(half)) for alpha, half, _ in
                       (profiles[i] for profiles, i in zip(options, indices))],
    }


if __name__ == "__main__":
    for include in (True, False):
        print(fit(include))

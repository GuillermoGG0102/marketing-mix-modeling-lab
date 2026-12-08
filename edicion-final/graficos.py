from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from laboratorio import main, response
from MMM_Caso_Avanzado import fit

out = Path(__file__).parent / "figuras"
out.mkdir(exist_ok=True)
data, fitted, baseline, contributions, old, new, k, beta = main()
plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True,
                     "grid.alpha": .18, "figure.dpi": 190})
teal, blue, burnt = "#17695D", "#263F76", "#AB4F27"
dates = data.week.iloc[156:]
y = data.revenue.iloc[156:].to_numpy()
def save(fig, name):
    fig.savefig(out / f"{name}.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)

fig, axs = plt.subplots(2, 1, figsize=(7.1, 4.1), sharex=True, layout="constrained",
                        height_ratios=(2, 1))
axs[0].plot(dates, y / 1000, label="Observado", color=blue)
axs[0].plot(dates, fitted / 1000, "--", label="Predicho", color=teal)
axs[0].set_ylabel("Ventas netas (miles €)")
axs[0].legend(frameon=False, loc="upper left", ncol=2)
axs[1].axhline(0, color="grey", lw=1)
axs[1].plot(dates, (y-fitted)/1000, color=burnt)
axs[1].set_ylabel("Residuo (miles €)")
axs[1].set_xlabel("Semana de test · Madrid")
save(fig, "test")

fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.8), sharey=True, layout="constrained")
for j, (ax, name) in enumerate(zip(axs, ["Search", "Social", "TV"])):
    spend = data.iloc[:156, 0:][["search_spend", "social_spend", "tv_spend"][j]] / 1000
    x = np.linspace(0, spend.max()*1.08, 180)
    ax.axvspan(spend.min(), spend.max(), color=teal, alpha=.12)
    ax.plot(x, beta[j]*response(x, k[j])/1000, color=teal)
    ax.plot(old[j], beta[j]*response(old[j], k[j])/1000, "o", color=blue)
    ax.plot(new[j], beta[j]*response(new[j], k[j])/1000, "D", color=burnt)
    ax.set(title=name, xlabel="Gasto semanal (miles €)")
axs[0].set_ylabel("Ingreso incremental (miles €)")
save(fig, "curvas")

fig, ax = plt.subplots(figsize=(7.1, 3), layout="constrained")
x = np.arange(6)
labels = ["Search", "Social", "TV", "TikTok", "CRM", "OOH"]
advanced = fit(True)
truth = advanced["actual"] / 1e6
estimated = advanced["estimated"] / 1e6
ax.bar(x-.18, truth, width=.36, color=blue, label="Verdad sintética")
ax.bar(x+.18, estimated, width=.36, color=burnt, label="Estimación con control")
ax.set_xticks(x, labels)
ax.set_ylabel("Contribución en test (millones €)")
ax.legend(frameon=False)
save(fig, "recuperacion")

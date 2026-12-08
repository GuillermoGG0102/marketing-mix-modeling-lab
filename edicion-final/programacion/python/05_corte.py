import pandas as pd

sales = pd.read_csv("datos/ventas.csv", parse_dates=["week"])
cutoff = pd.Timestamp("2025-01-20")
train = sales.loc[sales["week"] < cutoff]
test = sales.loc[sales["week"] >= cutoff]
baseline = train.groupby("region")["revenue"].mean().rename("baseline")
scored = test.join(baseline, on="region", validate="many_to_one")
scored["error_abs"] = (scored["revenue"] - scored["baseline"]).abs()
assert train["week"].max() < test["week"].min()
assert scored["baseline"].notna().all()
print(scored[["region", "baseline", "error_abs"]].to_string(index=False))
print("MAE:", scored["error_abs"].mean())
assert scored["error_abs"].mean() == 110

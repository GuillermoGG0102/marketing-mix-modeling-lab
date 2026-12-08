import pandas as pd

keys = ["week", "region"]
media = pd.read_csv("datos/medios.csv")
sales = pd.read_csv("datos/ventas.csv")
spend = media.groupby(keys, as_index=False)["spend"].sum()
assert not sales[keys].isna().any().any()
assert not media[keys].isna().any().any()
panel = sales.merge(spend, on=keys, how="left", validate="one_to_one")
missing = panel.loc[panel["spend"].isna(), keys]
print(missing.to_string(index=False))
assert len(panel) == 6 and len(missing) == 1
assert panel["revenue"].sum() == sales["revenue"].sum() == 4480

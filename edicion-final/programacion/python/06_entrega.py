from pathlib import Path

import pandas as pd

media = pd.read_csv("datos/medios.csv")
weekly = media.groupby(["week", "region"], as_index=False)["spend"].sum()
assert not weekly.duplicated(["week", "region"]).any()
assert weekly["spend"].sum() == 900
output = Path("salidas/python_gasto_semanal.csv")
output.parent.mkdir(exist_ok=True)
weekly.to_csv(output, index=False)
print(output, len(weekly), weekly["spend"].sum())

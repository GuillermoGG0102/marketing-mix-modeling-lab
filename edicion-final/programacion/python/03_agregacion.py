import pandas as pd

media = pd.read_csv("datos/medios.csv")
weekly = media.groupby(
    ["week", "region"], as_index=False, dropna=False
)["spend"].sum()
print(weekly.to_string(index=False))
assert len(weekly) == 5
assert weekly["spend"].sum() == media["spend"].sum() == 900

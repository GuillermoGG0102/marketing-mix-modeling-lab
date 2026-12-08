import pandas as pd

media = pd.read_csv("datos/medios.csv", parse_dates=["week"])
madrid = media.loc[media["region"].eq("Madrid")]
print(len(madrid), madrid["spend"].sum())
assert len(madrid) == 6 and madrid["spend"].sum() == 670

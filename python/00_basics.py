# Run from repository root after generating data.
import pandas as pd
d = pd.read_csv("datasets/mmm_weekly.csv")
print(d.head())
print(d.dtypes)
print(d.shape)
print(d.groupby("region")["revenue"].sum())
d["total_spend"] = d[["search_spend","social_spend","tv_spend"]].sum(axis=1)
d["observed_ratio"] = d["revenue"] / d["total_spend"].where(d["total_spend"] > 0)
print(d[["week","region","observed_ratio"]].head())

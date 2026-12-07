"""Starter adapter; check installed PyMC-Marketing API before running."""
import pandas as pd
from pymc_marketing.mmm import MMM, GeometricAdstock, LogisticSaturation
d=pd.read_csv("datasets/mmm_weekly.csv").query("region=='Madrid'").sort_values("week")
d["week"]=pd.to_datetime(d.week)
channels=["search_spend","social_spend","tv_spend"]
controls=["trend","season","promo","price"]
X=d[["week"]+channels+controls].iloc[:156]
y=d.revenue.iloc[:156]
mmm=MMM(date_column="week",channel_columns=channels,control_columns=controls,adstock=GeometricAdstock(l_max=12),saturation=LogisticSaturation())
mmm.fit(X,y,chains=4,draws=1000,tune=1000,target_accept=.95,random_seed=42)
print(mmm.idata.posterior)

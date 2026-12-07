import pandas as pd
import statsmodels.formula.api as smf
d=pd.read_csv("datasets/mmm_weekly.csv")
d=d[d.region=="Madrid"].sort_values("week").copy()
for ch,decay,half in [("search",.25,18000),("social",.5,15000),("tv",.7,22000)]:
    stock=0; values=[]
    for spend in d[ch+"_spend"]:
        stock=spend+decay*stock
        values.append(stock/(half+stock))
    d[ch+"_response"]=values
formula="revenue ~ trend + season + promo + price + search_response + social_response + tv_response"
model=smf.ols(formula,d.iloc[:156]).fit()
pred=model.predict(d.iloc[156:])
print(model.summary())
print("Test MAE:",(pred-d.iloc[156:].revenue).abs().mean())

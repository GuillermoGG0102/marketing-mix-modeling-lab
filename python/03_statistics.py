import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
d=pd.read_csv("datasets/mmm_weekly.csv").query("region == 'Madrid'").sort_values("week")
train,test=d.iloc[:156],d.iloc[156:]
for formula in ["revenue ~ search_spend","revenue ~ search_spend + social_spend + tv_spend + trend + season + promo + price"]:
    m=smf.ols(formula,train).fit()
    print(m.summary())
    print("MAE:",(m.predict(test)-test.revenue).abs().mean())
d.select_dtypes("number").corr().to_csv("datasets/correlation.csv")
plt.scatter(d.search_spend,d.revenue,c=d.promo)
plt.xlabel("Search spend"); plt.ylabel("Revenue")
plt.savefig("datasets/search_scatter.png")

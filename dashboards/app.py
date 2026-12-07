import streamlit as st
import numpy as np
import pandas as pd
st.title("MMM Lab — simulador didáctico")
st.caption("Parámetros sintéticos conocidos; escenario estacionario, no recomendación real.")
a=np.array([.25,.5,.7]); h=np.array([18000,15000,22000]); b=np.array([45000,38000,55000])
channels=["Search","Social","TV"]
x=np.array([st.slider(c,0,50000,v,1000) for c,v in zip(channels,[18000,15000,22000])])
k=h*(1-a); y=b*x/(k+x)
st.metric("Gasto semanal",f"{x.sum():,.0f} €")
st.metric("Ingresos incrementales",f"{y.sum():,.0f} €")
st.metric("iROAS",f"{y.sum()/x.sum():.2f}x" if x.sum() else "N/A")
st.bar_chart(pd.Series(y,index=channels))
grid=np.arange(0,51000,1000)
st.line_chart(pd.DataFrame({c:b[i]*grid/(k[i]+grid) for i,c in enumerate(channels)},index=grid))
st.dataframe(pd.DataFrame({"channel":channels,"spend":x,"incremental_revenue":y,"mROAS":b*k/(k+x)**2}))

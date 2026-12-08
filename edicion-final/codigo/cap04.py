from scipy.stats import t
n=25; m=120; s=50; se=s/n**.5
q=t.ppf(.975,n-1)
print(m-q*se,m+q*se,2*t.sf(abs((m-100)/se),n-1))

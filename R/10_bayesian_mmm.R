# Requires brms and a working Stan toolchain.
library(brms)
d <- subset(read.csv("datasets/mmm_weekly.csv"),region=="Madrid")
d <- d[order(d$week),]
response <- function(x,a,h){s<-0;sapply(x,function(v){s<<-v+a*s;s/(h+s)})}
d$search <- response(d$search_spend,.25,18000)
d$social <- response(d$social_spend,.5,15000)
d$tv <- response(d$tv_spend,.7,22000)
for(n in c("trend","season","promo","price")) d[[n]] <- (d[[n]]-mean(d[[n]][1:156]))/sd(d[[n]][1:156])
d$y <- d$revenue/100000
fit <- brm(y~trend+season+promo+price+search+social+tv,data=d[1:156,],family=gaussian(),prior=c(prior(normal(0,.5),class=b),prior(normal(0,.6),class=b,coef=search,lb=0),prior(normal(0,.6),class=b,coef=social,lb=0),prior(normal(0,.6),class=b,coef=tv,lb=0)),chains=4,cores=1,seed=42,control=list(adapt_delta=.95))
print(summary(fit))
print(mean(abs(fitted(fit,newdata=d[157:208,])[,1]-d$y[157:208]))*100000)

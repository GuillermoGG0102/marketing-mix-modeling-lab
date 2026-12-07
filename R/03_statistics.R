d <- subset(read.csv("datasets/mmm_weekly.csv"),region=="Madrid")
d <- d[order(d$week),]
train <- d[1:156,]; test <- d[157:208,]
for (f in c("revenue ~ search_spend","revenue ~ search_spend + social_spend + tv_spend + trend + season + promo + price")) {
  m <- lm(as.formula(f),data=train)
  print(summary(m))
  print(mean(abs(predict(m,test)-test$revenue)))
}
write.csv(cor(d[sapply(d,is.numeric)]),"datasets/correlation_R.csv")
png("datasets/search_scatter_R.png")
plot(d$search_spend,d$revenue,col=d$promo+1,xlab="Search spend",ylab="Revenue")
dev.off()

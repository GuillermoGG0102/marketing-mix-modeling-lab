d <- read.csv("datasets/experiments.csv")
d$change <- d$post-d$pre
p <- merge(subset(d,treated==1),subset(d,treated==0),by="pair")
x <- (p$change.x-p$change.y)/5000
estimate <- mean(x); se <- sd(x)/sqrt(length(x))
for (prior in list(c(1,1),c(3,.5),c(0,5))) {
  v <- 1/(1/prior[2]^2+1/se^2)
  m <- v*(prior[1]/prior[2]^2+estimate/se^2)
  print(c(prior,m,sqrt(v),m+c(-1,1)*1.96*sqrt(v)))
}

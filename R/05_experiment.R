d <- read.csv("datasets/experiments.csv")
d$change <- d$post-d$pre
a <- subset(d,treated==1)
b <- subset(d,treated==0)
p <- merge(a,b,by="pair")
delta <- p$change.x-p$change.y
result <- t.test(delta)
print(result)
print(mean(delta)/5000)
print(result$conf.int/5000)

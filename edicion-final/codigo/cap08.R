set.seed(42); x <- 0; chain <- numeric(12000)
for(i in seq_along(chain)) {
  b <- x+rnorm(1)
  if(log(runif(1)) < min(0,-.5*(b*b-x*x))) x <- b
  chain[i] <- x
}
print(c(mean(chain[2001:12000]),sd(chain[2001:12000])))

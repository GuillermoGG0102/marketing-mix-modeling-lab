m0 <- 2; v0 <- 1; z <- 3; v <- .25
v1 <- 1/(1/v0+1/v); m1 <- v1*(m0/v0+z/v)
print(c(m1,v1,m1+c(-1,1)*1.96*sqrt(v1),sqrt(v1+v)))

f <- function(x,z) 100*x/(20+x)+80*z/(10+z)
d <- c(-1,1); g <- c(1.25,2); H <- diag(c(-.0625,-.2))
print(c(f(19,11)-f(20,10),sum(g*d),sum(g*d)+0.5*drop(t(d)%*%H%*%d)))

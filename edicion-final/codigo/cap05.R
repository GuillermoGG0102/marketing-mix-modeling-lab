set.seed(42); n <- 10000
w <- rnorm(n); z <- rnorm(n); u <- rnorm(n)
x <- .8*w+z+rnorm(n); y <- 2*x+3*z+u
print(c(cov(x,y)/var(x),cov(w,y)/cov(w,x)))

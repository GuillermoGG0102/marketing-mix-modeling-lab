a <- c(.25,.5,.7); h <- c(18000,15000,22000); b <- c(45000,38000,55000)
current <- c(18000,15000,22000); budget <- sum(current)
revenue <- function(x) b*x/(h*(1-a)+x)
marginal <- function(x) b*h*(1-a)/(h*(1-a)+x)^2
# KKT: find common marginal return subject to channel bounds.
allocation <- function(lambda) pmin(1.5*current,pmax(.5*current,sqrt(b*h*(1-a)/lambda)-h*(1-a)))
lambda <- uniroot(function(l) sum(allocation(l))-budget,c(1e-8,100),tol=1e-12)$root
x <- allocation(lambda)
stopifnot(abs(sum(x)-budget)<.01)
print(current);print(x);print(c(sum(revenue(current)),sum(revenue(x))));print(marginal(x))

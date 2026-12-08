phi <- .6; h <- 2; sigma <- 10; e <- 20
print(c(phi^h*e,sigma*sqrt(sum(phi^(2*(0:(h-1)))))))

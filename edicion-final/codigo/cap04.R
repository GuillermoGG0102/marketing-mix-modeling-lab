n <- 25; m <- 120; s <- 50; se <- s/sqrt(n)
q <- qt(.975,n-1)
print(c(m-q*se,m+q*se,2*pt(-abs((m-100)/se),n-1)))

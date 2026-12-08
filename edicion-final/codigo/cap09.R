f <- function(x) 100*x/(20+x)+80*(30-x)/(40-x)
r <- optimize(f,c(0,30),maximum=TRUE)
print(c(r$maximum,30-r$maximum,r$objective))

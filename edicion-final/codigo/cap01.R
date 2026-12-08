X <- rbind(c(1,2),c(2,4),c(3,6),c(1,0))
y <- c(5,10,15,3)
print(qr.solve(X,y)); print(svd(X)$d)

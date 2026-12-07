d <- subset(read.csv("datasets/mmm_weekly.csv"),region=="Madrid")
d <- d[order(d$week),]
y <- d$revenue
base <- cbind(1,as.matrix(d[c("trend","season","promo","price")]))
response <- function(x,a,h) {
 s <- 0
 sapply(x,function(v){s <<- v+a*s; s/(h+s)})
}
options <- lapply(c("search","social","tv"),function(ch){
 x <- d[[paste0(ch,"_spend")]]
 m <- median(x[1:104])
 g <- expand.grid(a=c(.1,.4,.7,.9),h=m*c(.5,1,2))
 lapply(seq_len(nrow(g)),function(i) list(a=g$a[i],h=g$h[i],v=response(x,g$a[i],g$h[i])))
})
best <- Inf; bestX <- NULL
for(i in seq_along(options[[1]])) for(j in seq_along(options[[2]])) for(k in seq_along(options[[3]])){
 c <- list(options[[1]][[i]],options[[2]][[j]],options[[3]][[k]])
 X <- cbind(base,c[[1]]$v,c[[2]]$v,c[[3]]$v)
 b <- lm.fit(X[1:104,],y[1:104])$coefficients
 if(anyNA(b)||any(tail(b,3)<0)) next
 mae <- mean(abs(X[105:156,]%*%b-y[105:156]))
 if(mae<best){best<-mae;bestX<-X;params<-lapply(c,function(z) c(z$a,z$h))}
}
stopifnot(!is.null(bestX))
b <- lm.fit(bestX[1:156,],y[1:156])$coefficients
print(best);print(params)
print(mean(abs(bestX[157:208,]%*%b-y[157:208])))
print(tail(b,3))
if(any(tail(b,3)<0)) warning("Negative refit coefficient")

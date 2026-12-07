keys <- c("week","region")
names <- c("sales","pricing","calendar","google_ads","meta_ads","offline_media")
tables <- lapply(names, function(n) read.csv(file.path("datasets/raw",paste0(n,".csv"))))
for (t in tables) {
  stopifnot(!anyDuplicated(t[keys]), !anyNA(t))
}
d <- Reduce(function(a,b) merge(a,b,by=keys,all=TRUE),tables)
stopifnot(nrow(d)==832, !anyNA(d))
stopifnot(all(d[grep("_spend$",names(d))]>=0))
write.csv(d,"datasets/mmm_rebuilt_R.csv",row.names=FALSE)
print(aggregate(revenue~region,d,sum))

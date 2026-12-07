# Starter adapter: requires Robyn and its Python Nevergrad dependency.
library(Robyn)
d <- subset(read.csv("datasets/mmm_weekly.csv"),region=="Madrid")
d <- d[order(d$week),]
d$week <- as.Date(d$week)
channels <- c("search_spend","social_spend","tv_spend")
hp <- list()
for (ch in channels) {
 hp[[paste0(ch,"_alphas")]] <- c(.5,3)
 hp[[paste0(ch,"_gammas")]] <- c(.3,1)
 hp[[paste0(ch,"_thetas")]] <- c(0,.9)
}
hp$train_size <- c(.6,.8)
inputs <- robyn_inputs(dt_input=d,date_var="week",dep_var="revenue",dep_var_type="revenue",context_vars=c("price","promo","season","trend"),paid_media_spends=channels,paid_media_vars=channels,window_start=min(d$week),window_end=max(d$week),adstock="geometric",hyperparameters=hp)
outputs <- robyn_run(InputCollect=inputs,iterations=2000,trials=3,ts_validation=TRUE)
print(outputs)

d <- read.csv("datasets/mmm_weekly.csv")
d <- d[d$region == "Madrid", ]
d <- d[order(d$week), ]
response <- function(x, decay, half) {
  stock <- 0
  sapply(x, function(spend) {
    stock <<- spend + decay * stock
    stock / (half + stock)
  })
}
d$search_response <- response(d$search_spend, .25, 18000)
d$social_response <- response(d$social_spend, .5, 15000)
d$tv_response <- response(d$tv_spend, .7, 22000)
model <- lm(revenue ~ trend + season + promo + price + search_response + social_response + tv_response, data=d[1:156,])
print(summary(model))
print(mean(abs(predict(model, d[157:208,])-d$revenue[157:208])))

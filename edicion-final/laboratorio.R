# Ejecutar desde la raíz de la carpeta del laboratorio. R base.
panel <- read.csv("datasets/mmm_weekly.csv")
data <- subset(panel, region == "Madrid")
data <- data[order(data$week), ]
channels <- c("search_spend", "social_spend", "tv_spend")
controls <- as.matrix(data[c("price", "promo", "season", "trend")])
spend <- as.matrix(data[channels])
y <- data$revenue
train <- 1:104
valid <- 105:156
test <- 157:208
stopifnot(nrow(data) == 208, all(diff(as.Date(data$week)) == 7),
          all(is.finite(c(spend, controls, y))), all(spend >= 0))

adstock <- function(x, retention) {
  stock <- numeric(length(x))
  previous <- 0
  for (i in seq_along(x)) {
    previous <- x[i] + retention * previous
    stock[i] <- previous
  }
  stock
}

center <- colMeans(controls[train, ])
deviation <- sqrt(colMeans(sweep(controls[train, ], 2, center)^2))
baseline <- cbind(1, scale(controls, center, deviation))
half <- apply(spend[train, ], 2, median)

design <- function(alpha) {
  media <- sapply(seq_along(channels), function(j) {
    stock <- adstock(spend[, j], alpha[j])
    stock / (half[j] + stock)
  })
  cbind(baseline, media)
}
fit <- function(x, idx) qr.solve(x[idx, ], y[idx])
grid <- expand.grid(a3 = c(.2, .5, .8), a2 = c(.2, .5, .8),
                    a1 = c(.2, .5, .8))[, c("a1", "a2", "a3")]
scores <- apply(grid, 1, function(alpha) {
  x <- design(alpha)
  mean(abs(y[valid] - x[valid, ] %*% fit(x, train)))
})
alpha <- unlist(grid[which.min(scores), ])
x <- design(alpha)
b <- fit(x, c(train, valid))
prediction <- drop(x[test, ] %*% b)
base <- drop(baseline[test, ] %*% b[seq_len(ncol(baseline))])
media <- tail(seq_along(b), length(channels))
contribution <- sweep(x[test, media], 2, b[media], "*")
stopifnot(isTRUE(all.equal(prediction, base + rowSums(contribution))))

print(alpha)
print(c(validation_mae = min(scores),
        test_mae = mean(abs(y[test] - prediction)),
        test_wape = sum(abs(y[test] - prediction)) / sum(abs(y[test])),
        seasonal_naive_mae = mean(abs(y[test] - y[valid]))))
print(colSums(contribution) / colSums(spend[test, ]))

# Para Hill con s=1, el óptimo interior satisface
# beta * K / (K + gasto)^2 = lambda. Proyectar a los límites
# y buscar lambda por bisección conserva el presupuesto.
beta <- b[media]
stopifnot(all(beta > 0))
current <- colMeans(spend[c(train, valid), ]) / 1000
k <- half * (1 - alpha) / 1000
minimum <- pmax(.7 * current, apply(spend[c(train, valid), ], 2, min)/1000)
maximum <- pmin(1.3 * current, apply(spend[c(train, valid), ], 2, max)/1000)
allocation <- function(lambda) pmin(maximum,
                                    pmax(minimum, sqrt(beta*k/lambda)-k))
lambda <- uniroot(function(z) sum(allocation(z))-sum(current),
                  c(.Machine$double.eps, max(beta/k)), tol=1e-12)$root
scenario <- allocation(lambda)
stopifnot(abs(sum(scenario)-sum(current)) < 1e-6)
response <- function(s) sum(beta*s/(k+s))
print(rbind(current, scenario))
print(c(steady_state_gain = response(scenario)-response(current)))

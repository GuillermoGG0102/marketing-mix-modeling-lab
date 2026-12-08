# Comprobación del fragmento de pooling del capítulo 7 en R base.
set.seed(42)
g <- factor(rep(c("A", "B", "C"), each = 30))
predictor <- rnorm(length(g))
X <- cbind(1, predictor)
y <- 3 + c(1, 2, 4)[as.integer(g)] * predictor + rnorm(length(g), sd = 0.1)
train <- rep(c(rep(TRUE, 24), rep(FALSE, 6)), 3)

G <- nlevels(g)
k <- ncol(X)
Z <- do.call(cbind, lapply(levels(g), function(r) {
  X * as.numeric(g == r)
}))
P <- kronecker(diag(G) - matrix(1/G, G, G), diag(k))
fit <- function(mask, lambda) {
  if (is.infinite(lambda)) {
    return(rep(qr.solve(X[mask, ], y[mask]), G))
  }
  qr.solve(rbind(Z[mask, ], sqrt(lambda)*P),
           c(y[mask], rep(0, nrow(P))))
}
b <- fit(train, 1000)
pred <- as.vector(Z %*% b)

# Lambda 0 coincide con ajustar cada región por separado.
separate <- unlist(lapply(levels(g), function(r) {
  mask <- train & g == r
  qr.solve(X[mask, ], y[mask])
}))
stopifnot(isTRUE(all.equal(fit(train, 0), separate)))
# Lambda infinita repite el ajuste común.
common <- rep(qr.solve(X[train, ], y[train]), nlevels(g))
stopifnot(isTRUE(all.equal(fit(train, Inf), common)))
# La solución intermedia se contrae hacia la común en este caso.
stopifnot(all(is.finite(pred)), sum((b - common)^2) < sum((separate - common)^2))
cat("Pooling penalizado: extremos independiente y común verificados.
")

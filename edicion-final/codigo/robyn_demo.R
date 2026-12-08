# Robyn 3.12.1. Usar R de escritorio con Nevergrad configurado por reticulate.
# Rscript codigo/robyn_demo.R datasets/mmm_weekly.csv
suppressPackageStartupMessages(library(Robyn))
args <- commandArgs(trailingOnly = TRUE)
smoke <- "--smoke" %in% args
args <- args[args != "--smoke"]
stopifnot(length(args) == 1)
data <- read.csv(args[[1]])
data <- data[data$region == "Madrid", ]
data$week <- as.Date(data$week)
data <- data[order(data$week), ][1:156, ]
stopifnot(nrow(data) == 156, all(diff(data$week) == 7))

channels <- c("search_spend", "social_spend", "tv_spend")
# Gasto como proxy de exposición para demostrar el esquema.
hyper <- list(train_size = c(.7, .8))
for (channel in channels) {
  hyper[[paste0(channel, "_alphas")]] <- c(.5, 3)
  hyper[[paste0(channel, "_gammas")]] <- c(.3, 1)
  hyper[[paste0(channel, "_thetas")]] <- c(0, .8)
}
inputs <- robyn_inputs(
  dt_input = data, date_var = "week", dep_var = "revenue",
  dep_var_type = "revenue", context_vars = c("price", "promo", "season", "trend"),
  paid_media_spends = channels, paid_media_vars = channels,
  adstock = "geometric", hyperparameters = hyper
)
cores <- as.integer(Sys.getenv("ROBYN_CORES", "1"))
stopifnot(is.finite(cores), cores >= 1L)
result <- robyn_run(InputCollect = inputs,
                    iterations = if (smoke) 120L else 2000L,
                    trials = if (smoke) 1L else 5L,
                    ts_validation = TRUE, cores = cores, seed = 42)
trials <- grep("^trial[0-9]+$", names(result), value = TRUE)
stopifnot(length(trials) == if (smoke) 1L else 5L)
for (trial in trials) {
  candidates <- result[[trial]]$resultCollect$resultHypParam
  stopifnot(nrow(candidates) > 0, any(is.finite(candidates$nrmse_val)))
  cat(trial, "| candidatos:", nrow(candidates),
      "| NRMSE de validación mínimo:", min(candidates$nrmse_val, na.rm = TRUE), "\n")
}
cat("R:", as.character(getRversion()),
    "| Nevergrad:", as.character(reticulate::import("nevergrad")$`__version__`), "\n")
cat("Ajuste terminado. Robyn:", as.character(packageVersion("Robyn")), "\n")

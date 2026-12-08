media <- read.csv("datos/medios.csv")
weekly <- aggregate(spend ~ week + region, data = media, FUN = sum)
stopifnot(!anyDuplicated(weekly[c("week", "region")]))
stopifnot(sum(weekly$spend) == 900)
dir.create("salidas", showWarnings = FALSE)
output <- "salidas/r_gasto_semanal.csv"
write.csv(weekly, output, row.names = FALSE)
print(c(archivo = output, filas = nrow(weekly), gasto = sum(weekly$spend)))

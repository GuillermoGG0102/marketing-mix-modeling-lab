coste_por_pedido <- function(gasto, pedidos) {
  if (pedidos <= 0) return(NA_real_)
  gasto / pedidos
}

print(coste_por_pedido(240, 12))
stopifnot(coste_por_pedido(240, 12) == 20)
stopifnot(is.na(coste_por_pedido(240, 0)))

def coste_por_pedido(gasto, pedidos):
    if pedidos <= 0:
        return None
    return gasto / pedidos


print(coste_por_pedido(240, 12))
assert coste_por_pedido(240, 12) == 20
assert coste_por_pedido(240, 0) is None

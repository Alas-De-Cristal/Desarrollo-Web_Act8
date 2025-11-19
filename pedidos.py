# pedidos.py

pedidos = []  # Cada pedido es un diccionario: {"mesa": nº, "platos": lista, "total": valor}

def agregar_pedido(mesa, platos, total):
    pedido = {"mesa": mesa, "platos": platos, "total": total}
    pedidos.append(pedido)

def entregar_pedido(mesa):
    for p in pedidos:
        if p["mesa"] == mesa:
            pedidos.remove(p)
            return True
    return False

def mostrar_pedidos():
    return pedidos

# inventario.py

inventario = {}       # producto → cantidad
agotados = set()      # productos sin stock

def agregar_producto(nombre, cantidad):
    inventario[nombre] = cantidad

def vender_producto(nombre, cantidad):
    if nombre not in inventario:
        return "Producto no existe."

    if inventario[nombre] < cantidad:
        return "Stock insuficiente."

    inventario[nombre] -= cantidad

    if inventario[nombre] == 0:
        agotados.add(nombre)

    return "Venta registrada."

def mostrar_inventario():
    return inventario, agotados

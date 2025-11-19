# main.py

from turnos_medicos import *
from asistencia import *
from inventario import *
from encuesta import *
from pedidos import *

def menu_principal():
    print("""
========== MENÚ PRINCIPAL ==========
1. Sistema de turnos médicos
2. Control de asistencia
3. Inventario de tienda
4. Encuesta de satisfacción
5. Pedidos del restaurante
6. Salir
""")

def menu_turnos():
    print("""
--- SISTEMA DE TURNOS MÉDICOS ---
1. Agregar paciente
2. Atender paciente
3. Mostrar pacientes
4. Volver
""")

def menu_asistencia():
    print("""
--- CONTROL DE ASISTENCIA ---
1. Registrar asistencia
2. Verificar asistencia
3. Total asistentes
4. Volver
""")

def menu_inventario():
    print("""
--- INVENTARIO DE TIENDA ---
1. Agregar producto
2. Vender producto
3. Mostrar inventario
4. Volver
""")

def menu_encuesta():
    print("""
--- ENCUESTA DE SATISFACCIÓN ---
1. Agregar respuesta
2. Calcular media de satisfacción
3. Ver comentarios negativos
4. Volver
""")

def menu_pedidos():
    print("""
--- PEDIDOS DEL RESTAURANTE ---
1. Agregar pedido
2. Entregar pedido
3. Mostrar pedidos pendientes
4. Volver
""")

def main():
    while True:
        menu_principal()
        opcion = input("Seleccione una opción: ")

        # Turnos médicos
        if opcion == "1":
            while True:
                menu_turnos()
                op = input("Opción: ")

                if op == "1":
                    n = input("Nombre: ")
                    e = int(input("Edad: "))
                    esp = input("Especialidad: ")
                    agregar_paciente(n, e, esp)

                elif op == "2":
                    print("Atendido:", atender_paciente())

                elif op == "3":
                    print("Pacientes:", mostrar_pacientes())

                elif op == "4":
                    break

        # Asistencia
        elif opcion == "2":
            while True:
                menu_asistencia()
                op = input("Opción: ")

                if op == "1":
                    n = input("Nombre: ")
                    h = input("Hora de ingreso: ")
                    if registrar_asistencia(n, h):
                        print("Registrado.")
                    else:
                        print("Ya estaba registrado.")

                elif op == "2":
                    n = input("Nombre: ")
                    print("¿Asistió?:", verificar_asistencia(n))

                elif op == "3":
                    print("Total asistentes:", total_asistentes())

                elif op == "4":
                    break

        # Inventario
        elif opcion == "3":
            while True:
                menu_inventario()
                op = input("Opción: ")

                if op == "1":
                    p = input("Producto: ")
                    c = int(input("Cantidad: "))
                    agregar_producto(p, c)

                elif op == "2":
                    p = input("Producto: ")
                    c = int(input("Cantidad: "))
                    print(vender_producto(p, c))

                elif op == "3":
                    inv, agot = mostrar_inventario()
                    print("Inventario:", inv)
                    print("Agotados:", agot)

                elif op == "4":
                    break

        # Encuesta
        elif opcion == "4":
            while True:
                menu_encuesta()
                op = input("Opción: ")

                if op == "1":
                    c = input("Cliente: ")
                    p = int(input("Puntuación (1-10): "))
                    com = input("Comentario: ")
                    agregar_respuesta(c, p, com)

                elif op == "2":
                    print("Media:", calcular_media())

                elif op == "3":
                    print("Comentarios negativos:", comentarios_negativos())

                elif op == "4":
                    break

        # Pedidos del restaurante
        elif opcion == "5":
            while True:
                menu_pedidos()
                op = input("Opción: ")

                if op == "1":
                    mesa = int(input("Mesa: "))
                    platos = input("Platos (separados por coma): ").split(",")
                    total = float(input("Total: "))
                    agregar_pedido(mesa, platos, total)

                elif op == "2":
                    mesa = int(input("Mesa a entregar: "))
                    print("Entregado:", entregar_pedido(mesa))

                elif op == "3":
                    print("Pedidos pendientes:", mostrar_pedidos())

                elif op == "4":
                    break

        elif opcion == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()

# turnos_medicos.py

# Cada paciente es una tupla: (nombre, edad, especialidad)
# Los pacientes se guardan en una lista que funciona como cola

cola_pacientes = []

def agregar_paciente(nombre, edad, especialidad):
    paciente = (nombre, edad, especialidad)
    cola_pacientes.append(paciente)

def atender_paciente():
    if len(cola_pacientes) == 0:
        return "No hay pacientes en espera."
    return cola_pacientes.pop(0)

def mostrar_pacientes():
    return cola_pacientes

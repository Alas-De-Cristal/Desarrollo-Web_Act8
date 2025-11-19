# asistencia.py

asistentes = set()  # Para evitar duplicados
registro_horas = {}  # Diccionario: nombre → hora

def registrar_asistencia(nombre, hora):
    if nombre in asistentes:
        return False
    asistentes.add(nombre)
    registro_horas[nombre] = hora
    return True

def verificar_asistencia(nombre):
    return nombre in asistentes

def total_asistentes():
    return len(asistentes)

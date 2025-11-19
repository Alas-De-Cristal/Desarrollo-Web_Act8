# encuesta.py

respuestas = []  # Cada respuesta es una tupla: (cliente, puntuación, comentario)

def agregar_respuesta(cliente, puntuacion, comentario):
    respuestas.append((cliente, puntuacion, comentario))

def calcular_media():
    if len(respuestas) == 0:
        return 0
    total = sum([r[1] for r in respuestas])
    return total / len(respuestas)

def comentarios_negativos():
    return [r for r in respuestas if r[1] < 5]

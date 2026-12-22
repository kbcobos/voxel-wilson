"""El rostro del gato: ojos, nariz, boca y bigotes."""
import math

from app.modelos.cabeza import ALTO, ANCHO, FONDO

VERDE = (110, 205, 90)
NEGRO = (20, 15, 20)
BRILLO = (255, 255, 255)
ROSA = (245, 130, 140)
MARRON = (80, 40, 30)
BLANCO = (245, 240, 230)


def profundidad_cara(x, y):
    """Calcula cuánto sale la cabeza hacia adelante en ese punto (x, y).

    Sirve para pegar cada detalle sobre la superficie, sin que quede
    flotando ni enterrado dentro de la cabeza.
    """
    resto = 1 - (x / ANCHO) ** 2 - (y / ALTO) ** 2
    if resto <= 0:
        return 0
    return round(FONDO * math.sqrt(resto))


def crear_ojo(centro_x, centro_y):
    """Un ojo verde de 3x3 cubitos con pupila vertical y un brillo."""
    ojo = []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            x, y = centro_x + dx, centro_y + dy
            if dx == 0:
                color = NEGRO
            elif dx == -1 and dy == 1:
                color = BRILLO
            else:
                color = VERDE
            ojo.append((x, y, profundidad_cara(x, y) + 1, color))
    return ojo


def crear_nariz():
    """Un triángulo rosado: tres cubitos arriba y uno abajo."""
    puntos = [(-1, -1), (0, -1), (1, -1), (0, -2)]
    return [(x, y, profundidad_cara(x, y) + 2, ROSA) for x, y in puntos]


def crear_boca():
    """Una línea bajo la nariz que se abre en forma de 'w'."""
    puntos = [(0, -3),
              (-1, -4), (-2, -4), (-3, -3),
              (1, -4), (2, -4), (3, -3)]
    return [(x, y, profundidad_cara(x, y) + 1, MARRON) for x, y in puntos]


def crear_bigotes():
    """Dos bigotes a cada lado. Salen de la mejilla y se alejan."""
    bigotes = []
    for lado in (-1, 1):
        for i in range(7):
            x = lado * (6 + i)
            superior = -2 + i // 4
            inferior = -3 - i // 3
            for y in (superior, inferior):
                z = max(profundidad_cara(x, y), 0) + 1
                bigotes.append((x, y, z, BLANCO))
    return bigotes


def crear_rostro():
    return (crear_ojo(-4, 2) + crear_ojo(4, 2)
            + crear_nariz() + crear_boca() + crear_bigotes())

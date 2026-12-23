"""Escribe la dedicatoria con cubitos."""
import pygame

from app import config
from app.modelos.letras import LETRAS

COLOR_LETRA = (240, 140, 40)
SOMBRA = (120, 60, 15)

ANCHO_LETRA = 5
SEPARACION = 1
ANCHO_ESPACIO = 3
PROFUNDIDAD = 3


def calcular_posiciones(texto):
    """Devuelve la columna y la fila de cada cubito, y el ancho total."""
    posiciones = []
    columna = 0

    for letra in texto:
        if letra == " ":
            columna += ANCHO_ESPACIO
            continue

        for fila, linea in enumerate(LETRAS[letra]):
            for i, simbolo in enumerate(linea):
                if simbolo == "#":
                    posiciones.append((columna + i, fila))
        columna += ANCHO_LETRA + SEPARACION

    return posiciones, columna - SEPARACION


def dibujar_texto(pantalla, texto, altura_y):
    """Dibuja el texto centrado, a la altura indicada."""
    posiciones, columnas = calcular_posiciones(texto)
    lado = config.LADO_LETRA
    inicio_x = (config.ANCHO - columnas * lado) // 2

    for columna, fila in posiciones:
        x = inicio_x + columna * lado
        y = altura_y + fila * lado
        pygame.draw.rect(pantalla, SOMBRA, (x + PROFUNDIDAD, y + PROFUNDIDAD, lado - 1, lado - 1))
        pygame.draw.rect(pantalla, COLOR_LETRA, (x, y, lado - 1, lado - 1))

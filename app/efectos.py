"""Luces cálidas: un resplandor de fondo y chispas que suben."""
import math
import random

import pygame

from app import config

CAPAS = 12
RADIO_HALO = 290
CANTIDAD_PUNTOS = 40
COLORES_PUNTOS = [(255, 170, 60), (255, 220, 120), (255, 130, 100)]


def dibujar_halo(pantalla, segundos):
    """Suma círculos de luz: en el centro se acumulan y brilla más."""
    pulso = 1 + 0.08 * math.sin(segundos * 3)
    centro = (config.ANCHO // 2, config.ALTO // 2 - 40)
    capa = pygame.Surface((config.ANCHO, config.ALTO))

    for i in range(CAPAS):
        radio = int(RADIO_HALO * pulso * (1 - i / CAPAS))
        capa.fill((0, 0, 0))
        pygame.draw.circle(capa, (9, 5, 2), centro, radio)
        pantalla.blit(capa, (0, 0), special_flags=pygame.BLEND_RGB_ADD)


def crear_puntos():
    """Cada punto guarda: [x, y, velocidad, color]."""
    return [[random.randint(0, config.ANCHO),
             random.randint(0, config.ALTO),
             random.uniform(0.3, 1.2),
             random.choice(COLORES_PUNTOS)]
            for _ in range(CANTIDAD_PUNTOS)]


def dibujar_puntos(pantalla, puntos):
    """Sube cada punto y, si sale por arriba, vuelve a aparecer abajo."""
    for punto in puntos:
        punto[1] -= punto[2]
        if punto[1] < 0:
            punto[0] = random.randint(0, config.ANCHO)
            punto[1] = config.ALTO

        pygame.draw.rect(pantalla, punto[3], (punto[0], int(punto[1]), 4, 4))
        
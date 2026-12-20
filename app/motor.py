import math

import pygame

from app import config


def proyectar(x, y, z, angulo):
    """Gira un punto y calcula en qué lugar de la pantalla va."""
    # Ladea el micrófono antes de girarlo
    lado = config.INCLINACION_LATERAL
    x, y = (x * math.cos(lado) + y * math.sin(lado),
            y * math.cos(lado) - x * math.sin(lado))

    # Giro de costado
    x_girado = x * math.cos(angulo) - z * math.sin(angulo)
    z_girado = x * math.sin(angulo) + z * math.cos(angulo)

    # Inclinación hacia adelante
    y_final = y * math.cos(config.INCLINACION) - z_girado * math.sin(config.INCLINACION)
    profundidad = y * math.sin(config.INCLINACION) + z_girado * math.cos(config.INCLINACION)

    # Perspectiva: lo que está cerca se ve más grande
    zoom = config.DISTANCIA_CAMARA / (config.DISTANCIA_CAMARA - profundidad)
    pantalla_x = config.ANCHO / 2 + x_girado * config.ESCALA * zoom
    pantalla_y = config.ALTO / 2 - y_final * config.ESCALA * zoom
    return pantalla_x, pantalla_y, profundidad, zoom


def dibujar(pantalla, voxels, angulo, flotacion):
    puntos = []
    for x, y, z, color in voxels:
        px, py, profundidad, zoom = proyectar(x, y, z, angulo)
        puntos.append((profundidad, px, py + flotacion, zoom, color))

    # Se dibuja primero lo lejano, así lo cercano lo tapa
    puntos.sort(key=lambda punto: punto[0])

    for profundidad, px, py, zoom, color in puntos:
        luz = max(0.45, min(1.0, 0.75 + profundidad / 60))
        color_con_luz = [int(c * luz) for c in color]
        lado = int(config.ESCALA * zoom) + 3
        cubito = pygame.Rect(0, 0, lado, lado)
        cubito.center = (int(px), int(py))
        pygame.draw.rect(pantalla, color_con_luz, cubito)

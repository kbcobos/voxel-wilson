NARANJA = (235, 125, 35)
NARANJA_CLARO = (250, 165, 80)

ANCHO = 11
ALTO = 9
FONDO = 9
GROSOR = 0.2


def elegir_color(x, y, z):
    """Más claro abajo (mejillas y boca), más oscuro arriba."""
    if y < -ALTO * 0.3:
        return NARANJA_CLARO
    return NARANJA


def crear_cabeza():
    """Recorre un bloque y se queda con la cáscara de la esfera achatada."""
    voxels = []
    for x in range(-ANCHO, ANCHO + 1):
        for y in range(-ALTO, ALTO + 1):
            for z in range(-FONDO, FONDO + 1):
                # 1.0 es justo la superficie de la esfera
                distancia = ((x / ANCHO) ** 2 + (y / ALTO) ** 2 + (z / FONDO) ** 2) ** 0.5

                if 1 - GROSOR <= distancia <= 1:
                    voxels.append((x, y, z, elegir_color(x, y, z)))
    return voxels

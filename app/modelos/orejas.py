"""Las orejas del gato: dos triángulos puntudos con el interior rosado."""

NARANJA = (235, 125, 35)
NARANJA_OSCURO = (190, 85, 20)
ROSA = (245, 160, 150)

ALTURA_OREJA = 8
MEDIO_ANCHO = 5
BASE_Y = 6
CENTRO_X = 6
INCLINACION = 0.12


def crear_oreja(lado):
    """Crea una oreja. lado = -1 (izquierda) o 1 (derecha)."""
    oreja = []
    for h in range(ALTURA_OREJA):
        # El ancho se achica a medida que sube: así queda la punta
        medio_ancho = MEDIO_ANCHO * (1 - h / ALTURA_OREJA)
        centro = CENTRO_X * lado + int(h * INCLINACION * lado * 3)

        for x in range(int(centro - medio_ancho), int(centro + medio_ancho) + 1):
            for z in range(-1, 4):
                interior = z == 3 and abs(x - centro) < medio_ancho - 1
                if interior:
                    color = ROSA
                elif h == ALTURA_OREJA - 1:
                    color = NARANJA_OSCURO
                else:
                    color = NARANJA
                oreja.append((x, BASE_Y + h, z, color))
    return oreja


def crear_orejas():
    return crear_oreja(-1) + crear_oreja(1)

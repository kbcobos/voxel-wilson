"""Junta todas las piezas del gato."""
from app.modelos.cabeza import crear_cabeza
from app.modelos.orejas import crear_orejas
from app.modelos.rostro import crear_rostro


def crear_gato():
    return crear_cabeza() + crear_orejas() + crear_rostro()

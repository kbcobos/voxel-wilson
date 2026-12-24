# Voxel-wilson

Una cabeza de gato naranja hecha de cubitos (voxels) que flota y gira entre luces cálidas, con una dedicatoria escrita en letras de cubitos. Hecho **solo con Python y pygame**, sin motores 3D ni librerías gráficas extra.

![Captura de voxel-wilson](docs/captura.png)

> Proyecto de fan, hecho con cariño para Rubius. El gato naranja es un diseño propio, inspirado en Wilson.

## Qué hace

- Dibuja un gato atigrado en 3D con más de 2000 cubitos.
- Lo hace girar y flotar suavemente.
- Aplica perspectiva y sombreado simple según la profundidad.
- Le arma la cara (ojos, nariz, boca y bigotes) pegada a la superficie de la cabeza.
- Escribe "RUBIUS" con letras dibujadas a mano en una grilla.
- Agrega un resplandor que late y chispas que suben.

## Tecnologías

- Python 3
- pygame-ce

## Cómo ejecutarlo

```bash
git clone https://github.com/kbcobos/voxel-wilson.git
cd voxel-wilson
pip install -r requirements.txt
python main.py
```

## Cómo funciona

1. Cada pieza es una lista de voxels `(x, y, z, color)`.
2. `motor.py` rota cada punto con seno y coseno y le aplica perspectiva.
3. Los cubitos se ordenan de atrás hacia adelante para que lo cercano tape lo lejano.
4. `main.py` repite todo 60 veces por segundo, cambiando el ángulo y la altura.

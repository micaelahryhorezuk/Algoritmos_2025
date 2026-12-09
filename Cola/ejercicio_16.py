"""Cola de impresión: mayor número significa mayor prioridad."""

import importlib.util
from pathlib import Path

# Se reutiliza el heap del repositorio sin depender del directorio de ejecución.
ruta_heap = Path(__file__).resolve().parents[1] / "Grafo" / "heap.py"
especificacion = importlib.util.spec_from_file_location("heap_grafo", ruta_heap)
modulo_heap = importlib.util.module_from_spec(especificacion)
especificacion.loader.exec_module(modulo_heap)
HeapMax = modulo_heap.HeapMax


class ColaImpresion:
    def __init__(self):
        self.heap = HeapMax()
        self.contador = 0

    def encolar(self, nombre, prioridad):
        # Un contador menor representa una llegada anterior.
        self.heap.add((prioridad, -self.contador, nombre))
        self.contador += 1

    def desencolar(self):
        if self.esta_vacia():
            return None
        prioridad, orden, nombre = self.heap.remove()
        return nombre

    def esta_vacia(self):
        return self.heap.size() == 0


def main():
    cola = ColaImpresion()

    # a y b
    cola.encolar("Empleado 1", 1)
    cola.encolar("Empleado 2", 1)
    cola.encolar("Empleado 3", 1)
    print(cola.desencolar())

    # c, d y e
    cola.encolar("TI 1", 2)
    cola.encolar("TI 2", 2)
    cola.encolar("Gerente 1", 3)
    print(cola.desencolar())
    print(cola.desencolar())

    # f y g
    cola.encolar("Empleado 4", 1)
    cola.encolar("Empleado 5", 1)
    cola.encolar("Gerente 2", 3)
    while not cola.esta_vacia():
        print(cola.desencolar())
    return cola


if __name__ == "__main__":
    main()

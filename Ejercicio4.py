
# Ejercicio 4: Optimización de Rutas de Entrega​
# Objetivo: Utilizar un árbol para encontrar la mejor ruta de entrega de paquetes.


# Árbol: cada hijo tiene un costo desde su padre.
class Nodo:
    def __init__(self, nombre, costo=0):
        self.nombre = nombre      # lugar (Depósito, Zona, Entrega X, etc.)
        self.costo = costo        # costo desde el padre hasta este nodo
        self.hijos = []         

    def add(self, *nodos):
        self.hijos.extend(nodos)
        return self


def mejor_ruta(nodo):
    if not nodo.hijos:                 # hoja
        return 0, [nodo.nombre]

    mejor_costo = None
    mejor_camino = []
    for h in nodo.hijos:
        costo_sub, camino_sub = mejor_ruta(h)
        total = h.costo + costo_sub    # costo del salto + lo que queda
        if (mejor_costo is None) or (total < mejor_costo):
            mejor_costo = total
            mejor_camino = [nodo.nombre] + camino_sub  # camino_sub empieza en h

    return mejor_costo, mejor_camino


# Depósito con dos zonas; cada zona lleva a una entrega final.
raiz = Nodo("Depósito")
norte = Nodo("Zona Norte", costo=5).add(
    Nodo("Entrega A", costo=3),
    Nodo("Entrega B", costo=4),
)
sur = Nodo("Zona Sur", costo=6).add(
    Nodo("Entrega C", costo=2),
    Nodo("Entrega D", costo=5),
)
raiz.add(norte, sur)

costo, ruta = mejor_ruta(raiz)
print("Mejor ruta:", " -> ".join(ruta), "| Costo:", costo)


# Ejercicio 2: Organización Jerárquica​
# Utilizar un árbol para representar la estructura jerárquica de una empresa.​
# Implementar un algoritmo para encontrar todos los empleados bajo un gerente específico.


class Empleado:
    def __init__(self, nombre, puesto):
        self.nombre = nombre
        self.puesto = puesto
        self.subs = []  # subordinados

    def agregar(self, *personas):
        self.subs.extend(personas)
        return self


# usando preorder
def buscar(nodo, nombre):
    if nodo is None:
        return None
    if nodo.nombre == nombre:
        return nodo
    for h in nodo.subs:
        r = buscar(h, nombre)
        if r:
            return r
    return None

def empleados_bajo(raiz, nombre_gerente):
    gerente = buscar(raiz, nombre_gerente)
    if gerente is None:
        return []  # no encontrado

    resultado = []
    def recolectar(n):
        for h in n.subs:          # visitar hijos (preorden)
            resultado.append(h.nombre)
            recolectar(h)          # seguir bajando
    recolectar(gerente)
    return resultado


# Empleados
ceo  = Empleado("Ana", "CEO")
cto  = Empleado("Beto", "CTO")
mgr  = Empleado("Cata", "Manager")
dev1 = Empleado("Dani", "Dev")
dev2 = Empleado("Eva",  "Dev")

ceo.agregar(cto)
cto.agregar(mgr)
mgr.agregar(dev1, dev2)


print(empleados_bajo(ceo, "Cata"))   # ['Dani', 'Eva']
print(empleados_bajo(ceo, "Beto"))   # ['Cata', 'Dani', 'Eva']
print(empleados_bajo(ceo, "X"))      # []

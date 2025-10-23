
# Ejercicio 3: Sistema de Recomendación de Películas​
# Ojetivo: Utilizar un árbol para crear un sistema de recomendaciones de películas basado en géneros y preferencias de los usuarios.


# Árbol: genero -> tono -> películas
class Nodo:
    def __init__(self, clave=None, valor=None, peliculas=None):
        self.clave = clave
        self.valor = valor
        self.hijos = []
        self.peliculas = peliculas  # si no es None, es hoja

    def add(self, *nodos):
        self.hijos.extend(nodos); return self


def construir_arbol():
    accion = Nodo("genero", "Acción").add(
        Nodo("tono", "Intensa", peliculas=["John Wick"])
    )
    drama = Nodo("genero", "Drama").add(
        Nodo("tono", "Ligero", peliculas=["Forrest Gump"])
    )
    return Nodo().add(accion, drama)


def _recolectar_todo(nodo):
    if nodo is None: return []
    if nodo.peliculas is not None: return nodo.peliculas
    res = []
    for h in nodo.hijos:
        res += _recolectar_todo(h)
    return res

def recomendar(raiz, pref):
    actual = raiz
    while True:
        if actual.peliculas is not None:
            return actual.peliculas
        if not actual.hijos:
            return []

        # hijo que coincide con la preferencia del nivel
        match = None
        for h in actual.hijos:
            if h.clave in pref and pref[h.clave] == h.valor:
                match = h; break

        if match:
            actual = match                # seguimos bajando por el match
        else:
            return _recolectar_todo(actual)  # sin match: devolvemos todo lo posible



arbol = construir_arbol()
print(recomendar(arbol, {"genero": "Acción", "tono": "Intensa"}))  # ['John Wick']
print(recomendar(arbol, {"genero": "Drama",  "tono": "Ligero"}))   # ['Forrest Gump']
print(recomendar(arbol, {"genero": "Acción", "tono": "Ligera"}))   # ['John Wick'] 

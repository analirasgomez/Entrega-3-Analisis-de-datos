
# Ejercicio 1: Sistema de Archivos​
# Crear un árbol para representar un sistema de archivos. Cada nodo representa una carpeta o archivo.​
# Implementar un recorrido para listar todos los archivos de una carpeta específica.


class Nodo:
    def __init__(self, nombre, es_carpeta):
        self.nombre = nombre
        self.es_carpeta = es_carpeta
        self.izquierdo = None
        self.derecho = None

    def __repr__(self):
        return f"{'📁' if self.es_carpeta else '📄'} {self.nombre}"


# Busqueda + listado:
def buscar_carpeta_preorder(nodo, nombre):
    """Devuelve el nodo carpeta con 'nombre' usando PREORDEN."""
    if nodo is None:
        return None

    # visitar nodo
    if nodo.es_carpeta and nodo.nombre == nombre:
        return nodo

    # recorrer izquierdo
    encontrado = buscar_carpeta_preorder(nodo.izquierdo, nombre)
    if encontrado:
        return encontrado

    # recorrer derecho
    return buscar_carpeta_preorder(nodo.derecho, nombre)


def listar_archivos_preorder(nodo): #Imprime solo archivos en el subárbol de 'nodo' usando PREORDEN.
    if nodo is None:
        return

    # visitar nodo
    if not nodo.es_carpeta:
        print(f"📄 {nodo.nombre}")

    # recorrer izquierdo
    listar_archivos_preorder(nodo.izquierdo)

    # recorrer derecho
    listar_archivos_preorder(nodo.derecho)


def listar_archivos_en(raiz, nombre_carpeta):
    carpeta = buscar_carpeta_preorder(raiz, nombre_carpeta)
    if carpeta is None:
        print(f"No se encontró la carpeta '{nombre_carpeta}'.")
        return
    if not carpeta.es_carpeta:
        print(f"'{nombre_carpeta}' no es una carpeta.")
        return
    print(f"Archivos en '{nombre_carpeta}':")
    listar_archivos_preorder(carpeta)


#Sistema de archivos
# Raíz
raiz = Nodo("/", True)

# Nivel 1
raiz.izquierdo = Nodo("docs", True)
raiz.derecho  = Nodo("imagenes", True)

# Subárbol 'docs'
raiz.izquierdo.izquierdo = Nodo("README.md", False)
raiz.izquierdo.derecho   = Nodo("proyectos", True)

# 'proyectos' -> '2025' con dos archivos
raiz.izquierdo.derecho.izquierdo = Nodo("2025", True)
raiz.izquierdo.derecho.izquierdo.izquierdo = Nodo("informe.pdf", False)
raiz.izquierdo.derecho.izquierdo.derecho   = Nodo("datos.csv", False)

# Subárbol 'imagenes' con dos archivos
raiz.derecho.izquierdo = Nodo("logo.png", False)
raiz.derecho.derecho   = Nodo("banner.jpg", False)


listar_archivos_en(raiz, "docs")
listar_archivos_en(raiz, "imagenes")
listar_archivos_en(raiz, "2025")

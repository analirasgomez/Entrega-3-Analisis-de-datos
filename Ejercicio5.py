
# Ejercicio 5: Evaluación de Expresiones Matemáticas​
# Objetivo: Utilizar un árbol binario para evaluar expresiones matemáticas.


# Árbol binario: cada nodo es un número o un operador
class Nodo:
    def __init__(self, valor, izq=None, der=None):
        self.valor = valor
        self.izq = izq
        self.der = der

# --- utilidades ---
PRIORIDAD = {'+':1, '-':1, '*':2, '/':2}

def a_postfija(expr):
    tokens, num = [], ""
    for c in expr.replace(" ", ""):
        if c.isdigit() or c == '.':
            num += c
        else:
            if num:
                tokens.append(num); num = ""
            if c in PRIORIDAD or c in "()":
                tokens.append(c)
            else:
                return []  # token desconocido
    if num: tokens.append(num)

    salida, pila = [], []
    for t in tokens:
        if t.replace('.','',1).isdigit():
            salida.append(t)
        elif t in PRIORIDAD:
            while pila and pila[-1] in PRIORIDAD and PRIORIDAD[pila[-1]] >= PRIORIDAD[t]:
                salida.append(pila.pop())
            pila.append(t)
        elif t == '(':
            pila.append(t)
        elif t == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if not pila: return []
            pila.pop()  # quita '('
    while pila:
        if pila[-1] in '()': return []
        salida.append(pila.pop())
    return salida

def arbol_desde_postfija(post):
    """Construye el árbol binario a partir de la lista postfija."""
    if not post: return None
    pila = []
    for t in post:
        if t in PRIORIDAD:
            if len(pila) < 2: return None
            der, izq = pila.pop(), pila.pop()
            pila.append(Nodo(t, izq, der))
        else:
            pila.append(Nodo(float(t)))
    return pila[0] if len(pila) == 1 else None

def evaluar(nodo):
    """Evalúa el árbol. Devuelve float o None si algo no cuadra."""
    if nodo is None: return None
    if nodo.izq is None and nodo.der is None:
        return nodo.valor
    a = evaluar(nodo.izq)
    b = evaluar(nodo.der)
    if a is None or b is None: return None
    if nodo.valor == '+': return a + b
    if nodo.valor == '-': return a - b
    if nodo.valor == '*': return a * b
    if nodo.valor == '/': return None if b == 0 else a / b
    return None


def evaluar_expresion(expr):
    return evaluar(arbol_desde_postfija(a_postfija(expr)))

# ejemplos
print(evaluar_expresion("(3 + 5) * 2 - 4 / 2"))   # 14.0
print(evaluar_expresion("10 + 2 * 3"))            # 16.0
print(evaluar_expresion("7 / (3 - 3)"))           # None (división por cero)

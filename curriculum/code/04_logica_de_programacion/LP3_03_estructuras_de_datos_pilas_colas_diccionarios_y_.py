# Lógica de Programación · LP3 · Estructuras de datos: pilas, colas, diccionarios y árboles
#
# EXPLICADO FÁCIL:
# Una pila de platos (el último que pones es el primero que sacas), una fila del banco
# (el primero que llega es el primero que sale): cada estructura sirve para un
# problema.
#
# FÓRMULAS / SINTAXIS:
#   pila LIFO
#   cola FIFO
#   diccionario clave→valor
#   árbol
#   grafo

from collections import deque
pila = []; [pila.append(x) for x in "abc"]; print("pila sale:", pila.pop(), "(último en entrar)")
cola = deque(["Ana", "Luis", "Eva"]); print("cola sale:", cola.popleft(), "(primero en entrar)")
def balanceado(s):
    st = []
    for ch in s:
        if ch == "(": st.append(ch)
        elif ch == ")":
            if not st: return False
            st.pop()
    return not st
print("(()) →", balanceado("(())"), "   (() →", balanceado("(()"))

# --- RESULTADO ESPERADO ---
# pila sale: c (último en entrar)
# cola sale: Ana (primero en entrar)
# (()) → True    (() → False

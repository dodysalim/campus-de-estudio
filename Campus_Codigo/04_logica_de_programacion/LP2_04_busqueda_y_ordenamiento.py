# Lógica de Programación · LP2 · Búsqueda y ordenamiento
#
# EXPLICADO FÁCIL:
# Buscar una palabra en un diccionario ordenado es rapidísimo: abres por la mitad y
# descartas la mitad cada vez.
#
# FÓRMULAS / SINTAXIS:
#   lineal O(n)
#   binaria O(log n)
#   burbuja O(n²)
#   merge sort O(n log n)

def burbuja(a):
    a = a[:]
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j+1]: a[j], a[j+1] = a[j+1], a[j]
    return a
def binaria(a, x):
    lo, hi, pasos = 0, len(a) - 1, 0
    while lo <= hi:
        pasos += 1; mid = (lo + hi) // 2
        if a[mid] == x: return mid, pasos
        lo, hi = (mid + 1, hi) if a[mid] < x else (lo, mid - 1)
    return -1, pasos
d = burbuja([9, 3, 7, 1, 5]); print("ordenada:", d)
print("buscar 7 →", binaria(d, 7), "(posición, pasos)")

# --- RESULTADO ESPERADO ---
# ordenada: [1, 3, 5, 7, 9]
# buscar 7 → (3, 2) (posición, pasos)

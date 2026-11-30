# Excel · XL3 · Funciones dinámicas: FILTRAR, ORDENAR, UNICOS, SECUENCIA, LET y LAMBDA
#
# EXPLICADO FÁCIL:
# Con las funciones nuevas, una sola fórmula devuelve toda una lista que se «derrama»
# hacia abajo.
#
# FÓRMULAS / SINTAXIS:
#   =FILTRAR(A2:C100;C2:C100>100)
#   =UNICOS()
#   =ORDENAR()
#   =LET(x;…;x*2)
#   =LAMBDA()

import pandas as pd
df = pd.DataFrame({"Cliente": ["Ana", "Luis", "Eva", "Ana", "Raúl"], "Monto": [80, 150, 200, 120, 90]})
print("=FILTRAR(A:B;B:B>100) →\n", df[df.Monto > 100].to_string(index=False))
print("\n=UNICOS(A:A) →", list(df.Cliente.unique()))
print("=ORDENAR(B:B;;-1) →", sorted(df.Monto, reverse=True))

# --- RESULTADO ESPERADO ---
# =FILTRAR(A:B;B:B>100) →
#  Cliente  Monto
#    Luis    150
#     Eva    200
#     Ana    120
#
# =UNICOS(A:A) → ['Ana', 'Luis', 'Eva', 'Raúl']
# =ORDENAR(B:B;;-1) → [200, 150, 120, 90, 80]

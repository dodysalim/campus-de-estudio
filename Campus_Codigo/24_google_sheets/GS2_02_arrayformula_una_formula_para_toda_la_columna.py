# Google Sheets · GS2 · ARRAYFORMULA: una fórmula para toda la columna
#
# EXPLICADO FÁCIL:
# En lugar de copiar una fórmula a mil filas, escribes una sola que se aplica a todas.
#
# FÓRMULAS / SINTAXIS:
#   =ARRAYFORMULA(B2:B*C2:C)
#   SPLIT
#   REGEXEXTRACT
#   MAP + LAMBDA

precio = [10, 20, 30]; cant = [2, 1, 4]
print("=ARRAYFORMULA(B2:B*C2:C) →", [p*c for p, c in zip(precio, cant)])
print("=SPLIT(\"Ana,Luis,Eva\", \",\") →", "Ana,Luis,Eva".split(","))
print("=ARRAYFORMULA(SI(B2:B>15, \"caro\", \"barato\")) →", ["caro" if p > 15 else "barato" for p in precio])

# --- RESULTADO ESPERADO ---
# =ARRAYFORMULA(B2:B*C2:C) → [20, 20, 120]
# =SPLIT("Ana,Luis,Eva", ",") → ['Ana', 'Luis', 'Eva']
# =ARRAYFORMULA(SI(B2:B>15, "caro", "barato")) → ['barato', 'caro', 'caro']

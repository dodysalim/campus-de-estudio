# Lógica Matemática · LM3 · Inducción matemática
#
# EXPLICADO FÁCIL:
# Como fichas de dominó: si la primera cae y cada una derriba a la siguiente, caen
# todas.
#
# FÓRMULAS / SINTAXIS:
#   base + paso inductivo ⇒ P(n) ∀n ≥ n₀
#   Σ i = n(n+1)/2

for n in (1, 5, 10, 100):
    print(f"n={n}: suma = {sum(range(1, n+1))}  fórmula = {n*(n+1)//2}")
print("Paso inductivo: n(n+1)/2 + (n+1) = (n+1)(n+2)/2 ∎")

# --- RESULTADO ESPERADO ---
# n=1: suma = 1  fórmula = 1
# n=5: suma = 15  fórmula = 15
# n=10: suma = 55  fórmula = 55
# n=100: suma = 5050  fórmula = 5050
# Paso inductivo: n(n+1)/2 + (n+1) = (n+1)(n+2)/2 ∎

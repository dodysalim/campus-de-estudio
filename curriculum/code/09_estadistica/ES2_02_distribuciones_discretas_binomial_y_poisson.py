# Estadística · ES2 · Distribuciones discretas: binomial y Poisson
#
# EXPLICADO FÁCIL:
# Binomial: cuántas caras salen en 10 monedas. Poisson: cuántas llamadas llegan a un
# call center en una hora.
#
# FÓRMULAS / SINTAXIS:
#   P(X=k) = C(n,k)pᵏ(1−p)ⁿ⁻ᵏ
#   E = np
#   Poisson: e^(−λ)λᵏ/k!
#   E = Var = λ

from scipy import stats
b = stats.binom(10, 0.3)
print("P(X=3) =", round(b.pmf(3),4), " P(X≤3) =", round(b.cdf(3),4), " E =", b.mean(), " σ =", round(b.std(),3))
p = stats.poisson(4)
print("Poisson λ=4: P(X=0) =", round(p.pmf(0),4), " P(X≥6) =", round(p.sf(5),4))

# --- RESULTADO ESPERADO ---
# P(X=3) = 0.2668  P(X≤3) = 0.6496  E = 3.0  σ = 1.449
# Poisson λ=4: P(X=0) = 0.0183  P(X≥6) = 0.2149

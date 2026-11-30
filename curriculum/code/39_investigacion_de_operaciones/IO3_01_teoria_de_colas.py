# Investigación de Operaciones · IO3 · Teoría de colas
#
# EXPLICADO FÁCIL:
# Filas en el banco: cuántos cajeros pongo para que nadie espere demasiado, sin pagar
# de más.
#
# FÓRMULAS / SINTAXIS:
#   ρ = λ/μ
#   L = ρ/(1−ρ)
#   W = 1/(μ−λ)
#   Little L = λW

lam, mu = 8, 10
rho = lam/mu
L = rho/(1-rho); Lq = rho**2/(1-rho); W = 1/(mu-lam); Wq = rho/(mu-lam)
print(f"ρ={rho:.2f}  L={L:.2f}  Lq={Lq:.2f}  W={W*60:.1f} min  Wq={Wq*60:.1f} min")
for mu2 in (12, 20): print("si μ =", mu2, "→ espera en cola:", round((lam/mu2)/(mu2-lam)*60,1), "min")

# --- RESULTADO ESPERADO ---
# ρ=0.80  L=4.00  Lq=3.20  W=30.0 min  Wq=24.0 min
# si μ = 12 → espera en cola: 10.0 min
# si μ = 20 → espera en cola: 2.0 min

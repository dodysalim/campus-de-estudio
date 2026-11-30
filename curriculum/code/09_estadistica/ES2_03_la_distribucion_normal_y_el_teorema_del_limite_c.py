# Estadística · ES2 · La distribución normal y el teorema del límite central
#
# EXPLICADO FÁCIL:
# La campana de Gauss aparece en estaturas, errores de medida y sumas de muchas cosas
# pequeñas. El teorema del límite central explica por qué.
#
# FÓRMULAS / SINTAXIS:
#   Z = (X−μ)/σ
#   X̄ ~ N(μ, σ²/n)
#   68–95–99,7
#   exponencial: E = 1/λ

from scipy import stats
X = stats.norm(170, 10)
print("P(160 < X < 185) =", round(X.cdf(185)-X.cdf(160),4))
print("percentil 90 de estatura:", round(X.ppf(0.9),1), "cm")
print("z = ", (185-170)/10, " | P(Z>1.5) =", round(stats.norm.sf(1.5),4))
m = stats.norm(170, 10/36**.5); print("media de 36 personas > 173:", round(m.sf(173),4))

# --- RESULTADO ESPERADO ---
# P(160 < X < 185) = 0.7745
# percentil 90 de estatura: 182.8 cm
# z =  1.5  | P(Z>1.5) = 0.0668
# media de 36 personas > 173: 0.0359

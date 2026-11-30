# Cálculo Multivariable · CM1 · Vectores en el espacio: producto punto y cruz
#
# EXPLICADO FÁCIL:
# Un vector es una flecha: tiene tamaño y dirección, como 'camina 3 km al este y 4 al
# norte'. Con dos vectores puedes medir el ángulo entre ellos (punto) o hallar uno
# perpendicular (cruz).
#
# FÓRMULAS / SINTAXIS:
#   a·b = ‖a‖‖b‖cos θ
#   a × b = det[i j k; a; b]
#   ‖a × b‖ = área
#   a·(b×c) = volumen

import numpy as np
a, b = np.array([1,2,3]), np.array([4,-1,2])
print("a·b =", a@b, " ‖a‖ =", round(np.linalg.norm(a),3))
ang = np.degrees(np.arccos(a@b/(np.linalg.norm(a)*np.linalg.norm(b))))
print("ángulo =", round(ang,1), "°")
c = np.cross(a,b); print("a × b =", c, " perpendicular a a:", c@a == 0, " área =", round(np.linalg.norm(c),3))

# --- RESULTADO ESPERADO ---
# a·b = 8  ‖a‖ = 3.742
# ángulo = 62.2 °
# a × b = [ 7 10 -9]  perpendicular a a: True  área = 15.166

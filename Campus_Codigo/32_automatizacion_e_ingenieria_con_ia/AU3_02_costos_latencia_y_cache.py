# Automatización e Ingeniería con IA · AU3 · Costos, latencia y caché
#
# EXPLICADO FÁCIL:
# Cada pregunta al modelo cuesta dinero y tiempo. Un senior reduce ambos sin
# sacrificar calidad.
#
# FÓRMULAS / SINTAXIS:
#   costo = tokens_in·p_in + tokens_out·p_out
#   caché semántica
#   lotes
#   streaming
#   costo por tarea resuelta

p_in, p_out = 0.50/1e6, 1.50/1e6   # dólares por token (ejemplo)
tin, tout, llamadas = 1200, 300, 50000
costo = llamadas*(tin*p_in + tout*p_out)
print("costo mensual sin caché: $", round(costo,2))
print("con 40 % de aciertos de caché: $", round(costo*0.6,2))

# --- RESULTADO ESPERADO ---
# costo mensual sin caché: $ 52.5
# con 40 % de aciertos de caché: $ 31.5

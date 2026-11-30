# Full Stack: Backend · BE2 · Asincronía, colas y caché (Redis)
#
# EXPLICADO FÁCIL:
# Un restaurante no deja esperando al cliente mientras lava los platos: delega la
# tarea y sigue atendiendo.
#
# FÓRMULAS / SINTAXIS:
#   async/await
#   cola
#   trabajador
#   Redis
#   TTL
#   cache-aside
#   idempotencia

import asyncio, time
async def consulta(n, seg):
    await asyncio.sleep(seg); return f"servicio {n}"
async def main():
    t = time.perf_counter()
    r = await asyncio.gather(consulta(1,.3), consulta(2,.3), consulta(3,.3))
    print(r, "tiempo ≈", round(time.perf_counter()-t,1), "s (en paralelo; en serie serían 0.9 s)")
asyncio.run(main())

# --- RESULTADO ESPERADO ---
# ['servicio 1', 'servicio 2', 'servicio 3'] tiempo ≈ 0.3 s (en paralelo; en serie serían 0.9 s)

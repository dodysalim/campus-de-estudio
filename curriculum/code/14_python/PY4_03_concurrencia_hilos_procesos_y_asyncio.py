# Python · PY4 · Concurrencia: hilos, procesos y asyncio
#
# EXPLICADO FÁCIL:
# Hacer varias cosas a la vez puede ser de tres formas: varios cocineros en la misma
# cocina (hilos), varias cocinas (procesos) o un solo cocinero muy organizado que
# mientras espera que hierva el agua pica verduras (asyncio).
#
# FÓRMULAS / SINTAXIS:
#   ThreadPoolExecutor
#   ProcessPoolExecutor
#   async def / await
#   asyncio.gather
#   GIL

import asyncio
from concurrent.futures import ThreadPoolExecutor

async def pedir(n):
    await asyncio.sleep(0.01 * n)
    return n * n

async def main():
    return await asyncio.gather(*(pedir(i) for i in range(1, 5)))

print(asyncio.run(main()))

def cuadrado(x):
    return x * x

with ThreadPoolExecutor(max_workers=3) as ex:
    print(list(ex.map(cuadrado, range(5))))

# --- RESULTADO ESPERADO ---
# [1, 4, 9, 16]
# [0, 1, 4, 9, 16]

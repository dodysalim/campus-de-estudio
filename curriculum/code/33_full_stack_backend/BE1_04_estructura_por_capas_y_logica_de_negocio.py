# Full Stack: Backend · BE1 · Estructura por capas y lógica de negocio
#
# EXPLICADO FÁCIL:
# Un restaurante separa mesero, cocina y despensa. Un backend separa recepción de
# peticiones, reglas del negocio y acceso a datos.
#
# FÓRMULAS / SINTAXIS:
#   controlador → servicio → repositorio → base de datos
#   DTO
#   inyección de dependencias
#   hexagonal

class RepoMemoria:
    def __init__(self): self.d = {}
    def guardar(self, k, v): self.d[k] = v
    def leer(self, k): return self.d.get(k)
class ServicioPedidos:
    def __init__(self, repo): self.repo = repo
    def crear(self, id, total, cliente_vip):
        if total <= 0: raise ValueError("total inválido")
        desc = 0.1 if cliente_vip else 0
        self.repo.guardar(id, round(total*(1-desc),2)); return self.repo.leer(id)
s = ServicioPedidos(RepoMemoria())
print(s.crear(1, 200, True), s.crear(2, 200, False))

# --- RESULTADO ESPERADO ---
# 180.0 200

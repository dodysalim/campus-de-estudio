# Google Sheets · GS1 · Formato, filtros y vistas de filtro
#
# EXPLICADO FÁCIL:
# Ordena y filtra sin molestar a nadie: las vistas de filtro son solo para ti.
#
# FÓRMULAS / SINTAXIS:
#   Crear un filtro
#   Vista de filtro
#   Inmovilizar
#   Tabla
#   proteger rango

import pandas as pd
df = pd.DataFrame({"Producto": ["A","B","C","D"], "Estado": ["Activo","Inactivo","Activo","Activo"], "Stock": [30, 0, 12, 5]})
print("Vista de filtro (solo para mí): Estado = Activo, Stock ≥ 10\n", df[(df.Estado=="Activo") & (df.Stock>=10)].to_string(index=False))

# --- RESULTADO ESPERADO ---
# Vista de filtro (solo para mí): Estado = Activo, Stock ≥ 10
#  Producto Estado  Stock
#        A Activo     30
#        C Activo     12

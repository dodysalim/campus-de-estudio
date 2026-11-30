# Google Sheets · GS3 · Importar datos: IMPORTRANGE, IMPORTXML, IMPORTHTML y GOOGLEFINANCE
#
# EXPLICADO FÁCIL:
# Tu hoja puede traer datos de otras hojas, de páginas web y hasta cotizaciones, y se
# actualiza sola.
#
# FÓRMULAS / SINTAXIS:
#   =IMPORTRANGE(url;rango)
#   =IMPORTHTML
#   =IMPORTXML
#   =GOOGLEFINANCE
#   =GOOGLETRANSLATE

ejemplos = [
 ("=IMPORTRANGE(\"https://docs.google.com/spreadsheets/d/ID\", \"Ventas!A1:D\")", "trae el rango de otro libro"),
 ("=IMPORTHTML(\"https://…\", \"table\", 1)", "trae la primera tabla de una página"),
 ("=GOOGLEFINANCE(\"CURRENCY:USDEUR\")", "tipo de cambio dólar–euro"),
 ("=GOOGLETRANSLATE(A1, \"es\", \"en\")", "traduce el texto")]
for f, d in ejemplos: print(f, "→", d)

# --- RESULTADO ESPERADO ---
# =IMPORTRANGE("https://docs.google.com/spreadsheets/d/ID", "Ventas!A1:D") → trae el rango de otro libro
# =IMPORTHTML("https://…", "table", 1) → trae la primera tabla de una página
# =GOOGLEFINANCE("CURRENCY:USDEUR") → tipo de cambio dólar–euro
# =GOOGLETRANSLATE(A1, "es", "en") → traduce el texto

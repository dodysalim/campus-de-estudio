**Ciencia de Datos · 12**

# 12.13 · Terminal, pruebas unitarias y depuración

### Explicado fácil
La terminal es hablar con la computadora escribiendo órdenes en vez de hacer clics. Las pruebas unitarias son controles de calidad automáticos: cada vez que cambias algo, verifican que todo siga funcionando. Depurar es ser detective de errores.

### Explicación completa
La terminal permite trabajar con comandos: ls/dir (listar), cd (cambiar carpeta), mkdir (crear carpeta), python archivo.py. Las pruebas unitarias verifican cada función automáticamente (pytest). Depurar es encontrar y corregir errores usando prints, breakpoints y leyendo el traceback.

### Fórmulas y reglas

- def test_suma(): assert suma(2, 3) == 5


### Ejemplo

```
pytest ejecuta todas las funciones que empiezan con test_ y avisa cuál falla.
```

### Pregunta de práctica
Una prueba que verifica una sola función de forma aislada es una prueba:
- A) De integración
- B) Unitaria
- C) De sistema
- D) De aceptación

<details><summary>Ver respuesta</summary>

**B**. Unitaria.

</details>

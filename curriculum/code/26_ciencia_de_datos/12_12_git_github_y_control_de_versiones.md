**Ciencia de Datos · 12**

# 12.12 · Git, GitHub y control de versiones

### Explicado fácil
Git es como la función «guardar versión» de un videojuego: cada commit es un punto al que puedes volver si algo sale mal. Las ramas permiten probar cosas nuevas sin dañar lo que funciona. GitHub guarda todo en la nube para trabajar en equipo.

### Explicación completa
Git guarda el historial de cambios del código. Comandos: git init, git add, git commit -m "mensaje", git status, git log, git branch, git checkout/switch, git merge, git push, git pull. GitHub aloja repositorios en la nube y permite colaborar con pull requests.

### Fórmulas y reglas

$$\displaystyle \text{Flujo:}\ \text{editar } \to \text{git add } \to \text{git commit } \to \text{git push}$$


### Ejemplo

```
git switch -c nueva-funcion crea una rama para trabajar sin afectar main.
```

### Pregunta de práctica
¿Qué comando guarda una instantánea de los cambios preparados en el historial?
- A) git add
- B) git commit
- C) git push
- D) git clone

<details><summary>Ver respuesta</summary>

**B**. commit registra los cambios en el repositorio local.

</details>

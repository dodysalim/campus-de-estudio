**Lógica Matemática · LM3**

# LM3.4 · Lógica y computación: SAT, verificación y límites

### Idea intuitiva
Los programas, las bases de datos y la inteligencia artificial razonan con lógica; pero la lógica también tiene límites.

### Desarrollo
**Lógica y computación.** **SAT** decide si una fórmula booleana tiene una asignación que la haga V; es NP-completo, pero los *SAT solvers* modernos resuelven instancias enormes (verificación de chips, planificación). Otras ramas: lógica de predicados (Prolog, Datalog), difusa y probabilística (incertidumbre), temporal (verificar sistemas) y pruebas formales (Coq, Lean). **Límites:** incompletitud de Gödel y problema de la parada de Turing.

**Falacias frecuentes.** *Ad hominem* (atacar a la persona, no al argumento); *falsa dicotomía* («o conmigo o contra mí»); *pendiente resbaladiza* («si pasa A, pasará lo peor»); *apelación a la autoridad*; *post hoc* («ocurrió después, luego fue por eso»).

#### 💬 Conversación de estudio: «Demostrar»

**Profesor Mauricio:** Para probar una propiedad para todos los naturales, usa inducción: caso base y paso inductivo.

**Alumna Carla:** También por contradicción: supongo lo contrario y llego a un absurdo; o por contrarrecíproca.

**Mauricio:** ¿Y en computación?

**Carla:** La lógica se usa en circuitos con álgebra booleana y en verificación de programas.

### Resultados y fórmulas

- SAT
- NP-completo
- Prolog
- lógica difusa
- Gödel
- Turing
- falacias


### Otro ejemplo

Falacias frecuentes:
• Ad hominem: atacar a la persona y no al argumento.

• Falsa dicotomía: «o estás conmigo o contra mí».

• Pendiente resbaladiza: «si pasa A, pasará lo peor».

• Apelación a la autoridad: «lo dijo un famoso, entonces es cierto».

• Post hoc: «ocurrió después, entonces fue por eso».

### Ejercicios propuestos
1. ¿Qué es una falacia ad hominem?
2. ¿Qué es el problema de la parada?
3. ¿Para qué sirve un SAT solver?

<details><summary>Ver respuestas</summary>

1. Atacar a la persona en lugar del argumento
2. Decidir si un programa termina: no es decidible
3. Para verificar sistemas y resolver restricciones

</details>

### Problema de autoevaluación
El problema SAT consiste en…
- A) Ordenar una lista
- B) Sumar números
- C) Encriptar
- D) Hallar valores que hagan verdadera una fórmula

<details><summary>Ver respuesta</summary>

**D**. Satisfacibilidad.

</details>

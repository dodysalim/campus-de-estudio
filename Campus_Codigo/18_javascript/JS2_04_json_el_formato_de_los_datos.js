// JavaScript · JS2 · JSON: el formato de los datos
//
// EXPLICADO FÁCIL:
// JSON es el idioma común para intercambiar datos entre programas, como un formulario
// estándar que todos entienden. Parece un objeto de JavaScript, pero es texto.
//
// FÓRMULAS / SINTAXIS:
//   JSON.stringify(obj)
//   JSON.parse(texto)
//   claves con comillas dobles

const producto = { id: 1, nombre: "Laptop", precio: 800, etiquetas: ["tech", "oficina"] };
const texto = JSON.stringify(producto);
console.log(texto);
const copia = JSON.parse(texto);
console.log(copia.etiquetas[1]);
console.log(JSON.stringify(producto, null, 2));

// --- RESULTADO ESPERADO ---
// {"id":1,"nombre":"Laptop","precio":800,"etiquetas":["tech","oficina"]}
// oficina
// {
//   "id": 1,
//   "nombre": "Laptop",
//   "precio": 800,
//   "etiquetas": [
//     "tech",
//     "oficina"
//   ]
// }

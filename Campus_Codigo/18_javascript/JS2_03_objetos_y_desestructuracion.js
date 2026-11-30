// JavaScript · JS2 · Objetos y desestructuración
//
// EXPLICADO FÁCIL:
// Un objeto es una ficha con campos con nombre: nombre, edad, ciudad. Es como una
// cédula: cada dato tiene su etiqueta.
//
// FÓRMULAS / SINTAXIS:
//   const o = { clave: valor }
//   o.clave
//   Object.keys(o)
//   const { a, b } = o
//   { ...o, nueva: 1 }

const persona = {
  nombre: "Ana",
  edad: 28,
  saludar() { return `Soy ${this.nombre}`; }
};
persona.ciudad = "Quito";
const { nombre, edad } = persona;
console.log(nombre, edad);
console.log(persona.saludar());
console.log(Object.keys(persona));
const actualizado = { ...persona, edad: 29 };
console.log(actualizado.edad, persona.edad);

// --- RESULTADO ESPERADO ---
// Ana 28
// Soy Ana
// [ 'nombre', 'edad', 'saludar', 'ciudad' ]
// 29 28

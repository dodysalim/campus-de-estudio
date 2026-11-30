// JavaScript · JS1 · Variables y tipos: let, const y typeof
//
// EXPLICADO FÁCIL:
// let es una caja cuyo contenido puedes cambiar; const es una caja sellada que no se
// reemplaza. Es buena práctica usar const por defecto y let solo cuando el valor debe
// cambiar.
//
// FÓRMULAS / SINTAXIS:
//   const x = 1
//   let y = 2
//   typeof valor
//   === igualdad estricta
//   null vs undefined

const nombre = "Ana";
let edad = 28;
edad = edad + 1;
const activo = true;
console.log(nombre, edad, activo);
console.log(typeof nombre, typeof edad, typeof activo, typeof undefined);
console.log("5" == 5, "5" === 5);
console.log("5" + 3, "5" - 3);

// --- RESULTADO ESPERADO ---
// Ana 29 true
// string number boolean undefined
// true false
// 53 2

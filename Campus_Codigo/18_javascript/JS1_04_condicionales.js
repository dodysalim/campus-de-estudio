// JavaScript · JS1 · Condicionales
//
// EXPLICADO FÁCIL:
// Un condicional es una bifurcación: si hay sol, salgo; si no, me quedo. switch es una
// tabla de opciones.
//
// FÓRMULAS / SINTAXIS:
//   if / else if / else
//   c ? a : b
//   switch (x) { case 1: … break; default: … }

const nota = 15;
if (nota >= 18) {
  console.log("Excelente");
} else if (nota >= 14) {
  console.log("Aprobado");
} else {
  console.log("Reprobado");
}
console.log(nota >= 14 ? "Pasa" : "No pasa");
const dia = 3;
switch (dia) {
  case 1: console.log("Lunes"); break;
  case 3: console.log("Miércoles"); break;
  default: console.log("Otro");
}

// --- RESULTADO ESPERADO ---
// Aprobado
// Pasa
// Miércoles

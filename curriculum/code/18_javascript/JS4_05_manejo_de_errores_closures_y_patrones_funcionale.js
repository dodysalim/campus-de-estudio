// JavaScript · JS4 · Manejo de errores, closures y patrones funcionales
//
// EXPLICADO FÁCIL:
// Un closure es una mochila: la función se lleva consigo las variables del lugar donde
// nació. Es la base de muchos patrones, como contadores privados y funciones
// parciales.
//
// FÓRMULAS / SINTAXIS:
//   try / catch
//   Error.cause
//   closure
//   currying
//   memoización
//   ?.
//   ??
//   structuredClone

const memo = fn => { const c = new Map(); return n => c.has(n) ? c.get(n) : (c.set(n, fn(n)), c.get(n)); };
let llamadas = 0;
const cuadrado = memo(n => { llamadas++; return n * n; });
cuadrado(9); cuadrado(9); cuadrado(9);
console.log(llamadas);
class ErrorValidacion extends Error {}
try { throw new ErrorValidacion("edad inválida", { cause: "negativa" }); }
catch (e) { console.log(e instanceof ErrorValidacion, e.message, e.cause); }
const u = { perfil: null };
console.log(u.perfil?.nombre ?? "anónimo");

// --- RESULTADO ESPERADO ---
// 1
// true edad inválida negativa
// anónimo

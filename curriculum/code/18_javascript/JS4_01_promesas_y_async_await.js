// JavaScript · JS4 · Promesas y async/await
//
// EXPLICADO FÁCIL:
// Una promesa es un pagaré: 'te daré el resultado luego'. async/await te deja escribir
// esperas como si fueran líneas normales, sin quedar atascado en callbacks anidados.
//
// FÓRMULAS / SINTAXIS:
//   Promise
//   then / catch
//   async / await
//   Promise.all
//   allSettled
//   race
//   any

const espera = (ms, v) => new Promise(r => setTimeout(() => r(v), ms));
async function main() {
  const a = await espera(50, "A");
  const b = await espera(50, "B");
  console.log(a, b);
  const [c, d] = await Promise.all([espera(50, "C"), espera(50, "D")]);
  console.log(c, d);
  const r = await Promise.allSettled([espera(10, 1), Promise.reject(new Error("falló"))]);
  console.log(r.map(x => x.status));
}
main();

// --- RESULTADO ESPERADO ---
// A B
// C D
// [ 'fulfilled', 'rejected' ]

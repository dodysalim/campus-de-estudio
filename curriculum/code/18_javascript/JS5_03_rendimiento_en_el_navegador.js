// JavaScript · JS5 · Rendimiento en el navegador
//
// EXPLICADO FÁCIL:
// Una página rápida se siente bien. El truco: descargar menos, ejecutar menos y no
// bloquear al usuario.
//
// FÓRMULAS / SINTAXIS:
//   LCP
//   INP
//   CLS
//   code splitting
//   lazy loading
//   requestAnimationFrame
//   Web Workers
//   Lighthouse

const t0 = performance.now();
let suma = 0;
for (let i = 0; i < 1e6; i++) suma += i;
const ms = performance.now() - t0;
console.log(suma, ms >= 0);
// Regla: medir primero; optimizar solo lo que mide lento.

// --- RESULTADO ESPERADO ---
// 499999500000 true

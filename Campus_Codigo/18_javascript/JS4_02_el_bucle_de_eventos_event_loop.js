// JavaScript · JS4 · El bucle de eventos (event loop)
//
// EXPLICADO FÁCIL:
// JavaScript tiene un solo mesero que atiende de a una mesa por vez, pero anota los
// pedidos largos y vuelve cuando están listos. Ese mesero es el event loop.
//
// FÓRMULAS / SINTAXIS:
//   pila
//   microtareas
//   macrotareas
//   setTimeout
//   queueMicrotask
//   Web Workers

console.log("1 síncrono");
setTimeout(() => console.log("4 macrotarea"), 0);
Promise.resolve().then(() => console.log("3 microtarea"));
console.log("2 síncrono");

// --- RESULTADO ESPERADO ---
// 1 síncrono
// 2 síncrono
// 3 microtarea
// 4 macrotarea

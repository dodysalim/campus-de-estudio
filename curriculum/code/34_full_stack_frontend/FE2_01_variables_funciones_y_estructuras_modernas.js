// Full Stack: Frontend · FE2 · Variables, funciones y estructuras modernas
//
// EXPLICADO FÁCIL:
// JavaScript es el cerebro de la página: guarda datos, decide y reacciona a lo que
// haces.
//
// FÓRMULAS / SINTAXIS:
//   const / let
//   =>
//   {a, b} = obj
//   [...arr]
//   map / filter / reduce
//   ===
//   `plantilla ${x}`

const carrito = [{n:"Mouse",p:15,c:2},{n:"Teclado",p:40,c:1},{n:"Cable",p:5,c:4}];
const total = carrito.reduce((s,{p,c}) => s + p*c, 0);
const caros = carrito.filter(x => x.p > 10).map(x => x.n);
console.log(`Total: $${total}`, caros);

// --- RESULTADO ESPERADO ---
// Total: $90 [ 'Mouse', 'Teclado' ]

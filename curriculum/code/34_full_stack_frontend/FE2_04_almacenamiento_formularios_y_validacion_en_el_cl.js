// Full Stack: Frontend · FE2 · Almacenamiento, formularios y validación en el cliente
//
// EXPLICADO FÁCIL:
// El navegador tiene una libretita (localStorage) para recordar cosas pequeñas, y los
// formularios son la forma de pedirle datos al usuario.
//
// FÓRMULAS / SINTAXIS:
//   localStorage.setItem / getItem
//   JSON.stringify / parse
//   FormData
//   required / pattern
//   validar en cliente y servidor

const memoria = new Map();
const almacen = { setItem:(k,v)=>memoria.set(k,String(v)), getItem:k=>memoria.get(k) ?? null };
almacen.setItem("tema", JSON.stringify({modo:"oscuro", tam:16}));
const conf = JSON.parse(almacen.getItem("tema"));
console.log(conf.modo, conf.tam);
const valido = e => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e);
console.log(valido("ana@correo.com"), valido("ana@"));

// --- RESULTADO ESPERADO ---
// oscuro 16
// true false

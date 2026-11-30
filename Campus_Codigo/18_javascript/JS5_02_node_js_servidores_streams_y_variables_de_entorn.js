// JavaScript · JS5 · Node.js: servidores, streams y variables de entorno
//
// EXPLICADO FÁCIL:
// Node es JavaScript fuera del navegador: lee archivos, abre servidores y habla con
// bases de datos. Los streams son tuberías: procesas un archivo enorme por trocitos
// sin llenarlo todo en memoria.
//
// FÓRMULAS / SINTAXIS:
//   fs/promises
//   http
//   EventEmitter
//   streams
//   process.env
//   Express / Fastify
//   pino
//   SIGTERM

const { Readable, Transform } = require("node:stream");
const { pipeline } = require("node:stream/promises");
const mayus = new Transform({ transform(chunk, enc, cb) { cb(null, chunk.toString().toUpperCase()); } });
const salida = [];
const destino = new (require("node:stream").Writable)({ write(c, e, cb) { salida.push(c.toString()); cb(); } });
pipeline(Readable.from(["hola ", "mundo"]), mayus, destino).then(() => console.log(salida.join("")));

// --- RESULTADO ESPERADO ---
// HOLA MUNDO

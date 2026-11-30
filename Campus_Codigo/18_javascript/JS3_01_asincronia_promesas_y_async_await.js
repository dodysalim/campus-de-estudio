// JavaScript · JS3 · Asincronía: promesas y async/await
//
// EXPLICADO FÁCIL:
// Pedir una pizza no te obliga a quedarte parado esperando: sigues con tus cosas y
// cuando llega suena el timbre. Las promesas y async/await permiten que el programa no
// se congele mientras espera datos de internet o de un archivo.
//
// FÓRMULAS / SINTAXIS:
//   new Promise(…)
//   .then()
//   .catch()
//   async function f() { await … }
//   Promise.all([…])

const esperar = (ms, valor) => new Promise(resolve => setTimeout(() => resolve(valor), ms));

async function principal() {
  console.log("Pidiendo datos...");
  const a = await esperar(100, "datos A");
  console.log(a);
  const [b, c] = await Promise.all([esperar(50, "datos B"), esperar(80, "datos C")]);
  console.log(b, c);
  try {
    await Promise.reject(new Error("falló"));
  } catch (e) {
    console.log("Error capturado:", e.message);
  }
}
principal();

// --- RESULTADO ESPERADO ---
// Pidiendo datos...
// datos A
// datos B datos C
// Error capturado: falló

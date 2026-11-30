// Full Stack: Frontend · FE3 · Pruebas del frontend
//
// EXPLICADO FÁCIL:
// Probar el frontend es comprobar que, al hacer clic, ocurre lo esperado, antes de que
// lo descubra un cliente.
//
// FÓRMULAS / SINTAXIS:
//   Vitest / Jest
//   Testing Library
//   MSW
//   Playwright
//   axe
//   CI
//   probar comportamiento

const test = (n, f) => { try { f(); console.log("✔", n); } catch (e) { console.log("✘", n, e.message); } };
const igual = (a,b) => { if (JSON.stringify(a)!==JSON.stringify(b)) throw new Error(`esperaba ${b} y obtuve ${a}`); };
const formatearPrecio = n => "$" + n.toFixed(2);
test("formatea con dos decimales", () => igual(formatearPrecio(5), "$5.00"));
test("formatea miles", () => igual(formatearPrecio(1234.5), "$1234.50"));

// --- RESULTADO ESPERADO ---
// ✔ formatea con dos decimales
// ✔ formatea miles

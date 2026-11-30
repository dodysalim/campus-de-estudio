// JavaScript · JS5 · Pruebas y calidad: Vitest, Jest, Playwright
//
// EXPLICADO FÁCIL:
// Una app sin pruebas es como puente sin inspección. Las pruebas unitarias revisan
// piezas; las de extremo a extremo manejan el navegador como un usuario.
//
// FÓRMULAS / SINTAXIS:
//   describe / it / expect
//   mock
//   Testing Library
//   Playwright
//   ESLint
//   Prettier
//   CI

const test = require("node:test");
const assert = require("node:assert");
const suma = (a, b) => a + b;
test("suma dos números", () => { assert.strictEqual(suma(2, 3), 5); });
test("suma negativos", () => { assert.strictEqual(suma(-1, -1), -2); });

// --- RESULTADO ESPERADO ---
// ✔ suma dos números
// ✔ suma negativos
// 2 pruebas pasaron, 0 fallaron

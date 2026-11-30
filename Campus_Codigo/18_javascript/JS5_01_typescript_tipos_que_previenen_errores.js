// JavaScript · JS5 · TypeScript: tipos que previenen errores
//
// EXPLICADO FÁCIL:
// TypeScript es JavaScript con etiquetas de seguridad: el editor te avisa cuando
// intentas meter texto donde va un número, antes de ejecutar.
//
// FÓRMULAS / SINTAXIS:
//   interface
//   type
//   unión
//   genéricos
//   Partial / Pick / Omit
//   unknown
//   strict
//   Zod
//
// NOTA: es TypeScript: guárdalo como .ts y ejecútalo con: npx tsx archivo.ts

// Ejemplo en TypeScript (no se ejecuta en Node sin compilar)
type Resultado<T> = { ok: true; valor: T } | { ok: false; error: string };

function dividir(a: number, b: number): Resultado<number> {
  return b === 0 ? { ok: false, error: "división por cero" } : { ok: true, valor: a / b };
}
const r = dividir(10, 2);
if (r.ok) console.log(r.valor); else console.log(r.error);

// --- RESULTADO ESPERADO ---
// 5

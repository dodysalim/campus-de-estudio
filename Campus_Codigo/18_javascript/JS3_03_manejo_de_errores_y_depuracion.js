// JavaScript · JS3 · Manejo de errores y depuración
//
// EXPLICADO FÁCIL:
// Los errores son normales; lo importante es atraparlos y entender qué pasó, como un
// médico que lee los síntomas.
//
// FÓRMULAS / SINTAXIS:
//   try / catch / finally
//   throw new Error("…")
//   console.table
//   debugger

function dividir(a, b) {
  if (b === 0) throw new Error("No se puede dividir entre cero");
  return a / b;
}
try {
  console.log(dividir(10, 2));
  console.log(dividir(1, 0));
} catch (e) {
  console.log("Error:", e.message);
} finally {
  console.log("Listo");
}
try {
  null.nombre;
} catch (e) {
  console.log(e.name);
}

// --- RESULTADO ESPERADO ---
// 5
// Error: No se puede dividir entre cero
// Listo
// TypeError

// Full Stack: Frontend · FE2 · Asincronía y fetch: hablar con una API
//
// EXPLICADO FÁCIL:
// Pedir datos a un servidor tarda. Con async/await esperas la respuesta sin congelar
// la página.
//
// FÓRMULAS / SINTAXIS:
//   fetch
//   response.ok
//   await response.json()
//   try/catch
//   AbortController
//   estados: cargando / error / vacío

async function obtener(id) {
  const simulado = async (id) => id === 0 ? { ok:false, status:404 } : { ok:true, json: async () => ({ id, nombre:"Producto "+id }) };
  const r = await simulado(id);
  if (!r.ok) throw new Error("HTTP " + r.status);
  return r.json();
}
(async () => {
  console.log(await obtener(7));
  try { await obtener(0); } catch (e) { console.log("error:", e.message); }
})();

// --- RESULTADO ESPERADO ---
// { id: 7, nombre: 'Producto 7' }
// error: HTTP 404

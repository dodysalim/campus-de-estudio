// JavaScript · JS3 · Consumir una API con fetch
//
// EXPLICADO FÁCIL:
// Una API es un mostrador de servicio: pides datos con una dirección y el servidor te
// los devuelve, normalmente en JSON. fetch es la función con la que haces el pedido
// desde JavaScript.
//
// FÓRMULAS / SINTAXIS:
//   const r = await fetch(url)
//   await r.json()
//   r.ok
//   method: "POST"
//   body: JSON.stringify(datos)

async function obtenerUsuarios() {
  const respuesta = await fetch("https://jsonplaceholder.typicode.com/users?_limit=2");
  if (!respuesta.ok) throw new Error("Error " + respuesta.status);
  const usuarios = await respuesta.json();
  for (const u of usuarios) console.log(u.id, u.name);
}
obtenerUsuarios().catch(e => console.log("Falló:", e.message));

// --- RESULTADO ESPERADO ---
// 1 Leanne Graham
// 2 Ervin Howell

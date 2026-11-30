// JavaScript · JS2 · El DOM: manipular la página
//
// EXPLICADO FÁCIL:
// El DOM es el 'mapa' de la página web que el navegador construye. JavaScript puede
// leer ese mapa y cambiar cualquier parte: un texto, un color, un botón.
//
// FÓRMULAS / SINTAXIS:
//   document.querySelector("…")
//   el.textContent = "…"
//   el.classList.add("clase")
//   el.addEventListener("click", fn)
//
// NOTA: este ejemplo usa el DOM: pégalo en la consola del navegador (F12) o dentro de un archivo HTML.

<button id="btn">Haz clic</button>
<p id="msg"></p>
<script>
  const btn = document.querySelector("#btn");
  let veces = 0;
  btn.addEventListener("click", () => {
    veces++;
    document.querySelector("#msg").textContent = `Clics: ${veces}`;
  });
</script>

// --- RESULTADO ESPERADO ---
// (En el navegador) Cada clic sube el contador y muestra: Clics: 1, Clics: 2…

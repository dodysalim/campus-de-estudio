// Full Stack: Frontend · FE2 · El DOM y los eventos
//
// EXPLICADO FÁCIL:
// El DOM es el árbol de la página que JavaScript puede tocar: encontrar un botón,
// cambiar su texto, escuchar cuando lo presionas.
//
// FÓRMULAS / SINTAXIS:
//   querySelector
//   addEventListener
//   textContent
//   classList
//   delegación
//   evitar innerHTML con datos del usuario
//
// NOTA: este ejemplo usa el DOM: pégalo en la consola del navegador (F12) o dentro de un archivo HTML.

const boton = document.querySelector('#sumar');
const salida = document.querySelector('#contador');
let n = 0;
boton.addEventListener('click', () => {
  n++;
  salida.textContent = n;      // seguro: no interpreta HTML
  salida.classList.toggle('par', n % 2 === 0);
});

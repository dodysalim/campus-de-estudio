// JavaScript · JS5 · Seguridad web: XSS, CSRF, CORS y dependencias
//
// EXPLICADO FÁCIL:
// Nunca confíes en lo que escribe el usuario. Es como recibir paquetes: se
// inspeccionan antes de abrirlos.
//
// FÓRMULAS / SINTAXIS:
//   XSS
//   CSP
//   CSRF
//   SameSite
//   CORS
//   HttpOnly
//   consultas parametrizadas
//   npm audit

const entrada = "<img src=x onerror=alert(1)>";
const escapar = s => s.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
console.log(escapar(entrada));

// --- RESULTADO ESPERADO ---
// &lt;img src=x onerror=alert(1)&gt;

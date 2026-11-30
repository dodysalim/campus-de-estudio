// Full Stack: Frontend · FE3 · TypeScript y calidad de código
//
// EXPLICADO FÁCIL:
// TypeScript es JavaScript con etiquetas de seguridad: el editor te avisa de errores
// antes de ejecutar.
//
// FÓRMULAS / SINTAXIS:
//   interface
//   unión
//   genéricos
//   strict
//   ESLint
//   Prettier
//   Vite
//   Storybook
//   estructura por features
//
// NOTA: es TypeScript: guárdalo como .ts y ejecútalo con: npx tsx archivo.ts

interface Producto { id: number; nombre: string; precio: number }
type Estado<T> = { cargando: true } | { cargando: false; datos: T } | { error: string };

function mostrar(e: Estado<Producto[]>) {
  if ('error' in e) return e.error;
  if (e.cargando) return 'Cargando…';
  return e.datos.length + ' productos';
}

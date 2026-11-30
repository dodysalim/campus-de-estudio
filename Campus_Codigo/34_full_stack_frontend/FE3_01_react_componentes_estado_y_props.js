// Full Stack: Frontend · FE3 · React: componentes, estado y props
//
// EXPLICADO FÁCIL:
// En vez de tocar la página elemento por elemento, describes cómo debe verse según los
// datos, y React actualiza solo lo que cambió. Cada componente es una pieza
// reutilizable.
//
// FÓRMULAS / SINTAXIS:
//   componente
//   JSX
//   props
//   useState
//   useEffect
//   key
//   composición
//   Next.js

function Contador({ inicial = 0 }) {
  const [n, setN] = useState(inicial);
  return (
    <button onClick={() => setN(n + 1)}>
      Pulsaste {n} veces
    </button>
  );
}

<ul>{productos.map(p => <li key={p.id}>{p.nombre}</li>)}</ul>

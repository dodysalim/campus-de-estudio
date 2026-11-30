// Full Stack: Frontend · FE3 · Gestión de estado, rutas y datos del servidor
//
// EXPLICADO FÁCIL:
// A medida que la app crece, necesitas un lugar claro donde viven los datos y reglas
// para compartirlos.
//
// FÓRMULAS / SINTAXIS:
//   estado local / global / URL / servidor
//   Context
//   Zustand
//   Redux Toolkit
//   TanStack Query
//   React Router
//   Zod

// Estado del servidor con caché (TanStack Query)
const { data, isLoading, error } = useQuery({
  queryKey: ['productos', pagina],
  queryFn: () => fetch(`/api/productos?page=${pagina}`).then(r => r.json()),
});
if (isLoading) return <Cargando />;
if (error) return <ErrorMsg />;

// JavaScript · JS3 · Proyecto: lista de tareas
//
// EXPLICADO FÁCIL:
// Una lista de tareas es el primer proyecto de casi todos los programadores: agregar,
// marcar como hecha, borrar y contar. Reúne arreglos, objetos y funciones en algo
// útil.
//
// FÓRMULAS / SINTAXIS:
//   estado = [{ id, texto, hecha }]
//   agregar / completar / borrar
//   render
//   localStorage

let tareas = [];
let nextId = 1;
const agregar = (texto) => { tareas = [...tareas, { id: nextId++, texto, hecha: false }]; };
const completar = (id) => { tareas = tareas.map(t => t.id === id ? { ...t, hecha: true } : t); };
const borrar = (id) => { tareas = tareas.filter(t => t.id !== id); };
agregar("Estudiar JavaScript");
agregar("Hacer ejercicio");
agregar("Leer");
completar(1);
borrar(2);
console.log(tareas);
console.log("Pendientes:", tareas.filter(t => !t.hecha).length);

// --- RESULTADO ESPERADO ---
// [
//   { id: 1, texto: 'Estudiar JavaScript', hecha: true },
//   { id: 3, texto: 'Leer', hecha: false }
// ]
// Pendientes: 1

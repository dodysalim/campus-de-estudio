// Java · JV1 · Condicionales: if y switch
//
// EXPLICADO FÁCIL:
// Un condicional es una bifurcación. switch es una tabla de opciones, como el menú de
// un ascensor: según el número del botón, va a un piso distinto.
//
// FÓRMULAS / SINTAXIS:
//   if (c) { } else { }
//   switch (x) { case 1 -> … ; default -> … }
//   c ? a : b

// dentro de main
int nota = 15;
if (nota >= 18) {
    System.out.println("Excelente");
} else if (nota >= 14) {
    System.out.println("Aprobado");
} else {
    System.out.println("Reprobado");
}
int dia = 3;
String nombre = switch (dia) {
    case 1 -> "Lunes";
    case 2 -> "Martes";
    case 3 -> "Miércoles";
    default -> "Otro";
};
System.out.println(nombre);

// --- RESULTADO ESPERADO ---
// Aprobado
// Miércoles

// Java · JV1 · Operadores y formato de salida
//
// EXPLICADO FÁCIL:
// Los operadores son los símbolos para calcular y comparar. printf es como llenar un
// formulario con huecos: escribes la frase y le dices dónde van los valores.
//
// FÓRMULAS / SINTAXIS:
//   a % b resto
//   && || !
//   x++
//   s1.equals(s2)
//   printf("%d %s %.2f", …)

// dentro de main
int a = 17, b = 5;
System.out.println(a + b);
System.out.println(a % b);
System.out.println(a > b && b > 10);
String s1 = "hola", s2 = "ho" + "la";
System.out.println(s1.equals(s2));
System.out.printf("Total: %d unidades a $%.2f%n", 3, 4.5);

// --- RESULTADO ESPERADO ---
// 22
// 2
// false
// true
// Total: 3 unidades a $4.50

// Java · JV2 · Strings y StringBuilder
//
// EXPLICADO FÁCIL:
// Un String en Java es como un texto grabado en piedra: no se modifica; cada 'cambio'
// crea un texto nuevo. StringBuilder es la pizarra donde sí puedes borrar y escribir
// sin crear todo de nuevo.
//
// FÓRMULAS / SINTAXIS:
//   s.length()
//   s.charAt(i)
//   s.substring(a, b)
//   s.split(",")
//   s.contains(x)
//   new StringBuilder()
//   sb.append(x)

// dentro de main
String frase = "  Java es genial  ";
System.out.println(frase.trim().toUpperCase());
System.out.println(frase.trim().length());
System.out.println(frase.trim().substring(0, 4));
String[] partes = "pera,manzana,uva".split(",");
System.out.println(partes[1] + " " + partes.length);
StringBuilder sb = new StringBuilder();
for (int i = 1; i <= 3; i++) sb.append(i).append("-");
System.out.println(sb.reverse());

// --- RESULTADO ESPERADO ---
// JAVA ES GENIAL
// 14
// Java
// manzana 3
// -3-2-1

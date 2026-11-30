// Java · JV2 · Arreglos
//
// EXPLICADO FÁCIL:
// Un arreglo es una fila de casilleros del mismo tipo con un tamaño fijo, numerados
// desde 0. Si compraste 5 casilleros no puedes agregar un sexto: tendrías que pedir
// una fila más grande.
//
// FÓRMULAS / SINTAXIS:
//   int[] a = new int[5];
//   a.length
//   a[0]
//   Arrays.sort(a)
//   Arrays.toString(a)
//   int[][] m

import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] notas = {15, 9, 18, 12};
        System.out.println(notas.length);
        Arrays.sort(notas);
        System.out.println(Arrays.toString(notas));
        int suma = 0;
        for (int n : notas) suma += n;
        System.out.println("Promedio: " + (double) suma / notas.length);
        int[][] tabla = {{1, 2}, {3, 4}};
        System.out.println(tabla[1][0]);
    }
}

// --- RESULTADO ESPERADO ---
// 4
// [9, 12, 15, 18]
// Promedio: 13.5
// 3

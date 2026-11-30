// Java · JV4 · Genéricos y colecciones avanzadas
//
// EXPLICADO FÁCIL:
// Los genéricos son cajas con etiqueta: una Caja<Manzana> solo acepta manzanas, y el
// compilador te avisa si intentas meter una pera. Así los errores aparecen al escribir
// y no cuando el programa ya está funcionando.
//
// FÓRMULAS / SINTAXIS:
//   class Caja<T>
//   <T extends Comparable<T>>
//   ? extends T
//   PECS
//   TreeMap
//   PriorityQueue
//   List.of

import java.util.*;

public class Main {
    static <T extends Comparable<T>> T maximo(List<T> lista) {
        T m = lista.get(0);
        for (T x : lista) if (x.compareTo(m) > 0) m = x;
        return m;
    }
    public static void main(String[] args) {
        System.out.println(maximo(List.of(3, 9, 4)));
        System.out.println(maximo(List.of("pera", "uva", "manzana")));
        TreeMap<String, Integer> notas = new TreeMap<>();
        notas.put("Luis", 14); notas.put("Ana", 18); notas.put("Sofía", 16);
        System.out.println(notas);
        PriorityQueue<Integer> cola = new PriorityQueue<>(List.of(5, 1, 8, 3));
        System.out.println(cola.poll() + " " + cola.poll());
    }
}

// --- RESULTADO ESPERADO ---
// 9
// uva
// {Ana=18, Luis=14, Sofía=16}
// 1 3

// Java · JV2 · Colecciones: ArrayList y HashMap
//
// EXPLICADO FÁCIL:
// ArrayList es una lista que crece sola, como una libreta de notas con hojas
// ilimitadas. HashMap es una agenda de contactos: buscas por nombre y encuentras el
// teléfono.
//
// FÓRMULAS / SINTAXIS:
//   ArrayList<T>
//   list.add(x)
//   list.get(i)
//   list.size()
//   HashMap<K,V>
//   map.put(k, v)
//   map.get(k)
//   HashSet<T>

import java.util.*;

public class Main {
    public static void main(String[] args) {
        ArrayList<String> frutas = new ArrayList<>();
        frutas.add("pera");
        frutas.add("manzana");
        frutas.add("uva");
        frutas.remove("manzana");
        System.out.println(frutas + " tamaño " + frutas.size());

        HashMap<String, Integer> stock = new HashMap<>();
        stock.put("laptop", 5);
        stock.put("mouse", 20);
        stock.put("mouse", stock.get("mouse") - 2);
        System.out.println(stock.get("mouse"));
        System.out.println(stock.containsKey("silla"));
    }
}

// --- RESULTADO ESPERADO ---
// [pera, uva] tamaño 2
// 18
// false

// Java · JV4 · Optional y streams avanzados
//
// EXPLICADO FÁCIL:
// Optional es una caja que puede traer algo o venir vacía, y te obliga a pensar qué
// hacer en ambos casos. Así se evita el temido NullPointerException, 'el error del
// billón de dólares'.
//
// FÓRMULAS / SINTAXIS:
//   Optional.ofNullable
//   orElse
//   map
//   Collectors.groupingBy
//   counting
//   flatMap
//   parallelStream

import java.util.*;
import java.util.stream.*;

public class Main {
    record Venta(String ciudad, String producto, double total) {}
    static Optional<Venta> buscar(List<Venta> v, String p) {
        return v.stream().filter(x -> x.producto().equals(p)).findFirst();
    }
    public static void main(String[] args) {
        List<Venta> ventas = List.of(new Venta("Quito", "Mouse", 15), new Venta("Guayaquil", "Laptop", 800),
            new Venta("Quito", "Laptop", 800), new Venta("Cuenca", "Silla", 60));
        Map<String, Double> porCiudad = ventas.stream()
            .collect(Collectors.groupingBy(Venta::ciudad, TreeMap::new, Collectors.summingDouble(Venta::total)));
        System.out.println(porCiudad);
        System.out.println(buscar(ventas, "Silla").map(Venta::ciudad).orElse("no existe"));
        System.out.println(buscar(ventas, "Mesa").map(Venta::ciudad).orElse("no existe"));
        System.out.println(ventas.stream().collect(Collectors.partitioningBy(v -> v.total() > 100, Collectors.counting())));
    }
}

// --- RESULTADO ESPERADO ---
// {Cuenca=60.0, Guayaquil=800.0, Quito=815.0}
// Cuenca
// no existe
// {false=2, true=2}

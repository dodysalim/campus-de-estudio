// Java · JV3 · Proyecto: sistema de inventario
//
// EXPLICADO FÁCIL:
// Ahora juntas todo: una clase Producto, una lista para guardarlos y métodos que
// calculan el valor del inventario. Es como armar el sistema de una tienda pequeña.
//
// FÓRMULAS / SINTAXIS:
//   modelo (Producto)
//   lógica (Inventario)
//   Main
//   colecciones
//   pruebas con JUnit

import java.util.*;

class Producto {
    String nombre; double precio; int stock;
    Producto(String n, double p, int s) { nombre = n; precio = p; stock = s; }
    double valor() { return precio * stock; }
}
class Inventario {
    private final List<Producto> items = new ArrayList<>();
    void agregar(Producto p) { items.add(p); }
    double valorTotal() {
        double t = 0;
        for (Producto p : items) t += p.valor();
        return t;
    }
    Producto masCaro() {
        Producto m = items.get(0);
        for (Producto p : items) if (p.precio > m.precio) m = p;
        return m;
    }
}
public class Main {
    public static void main(String[] args) {
        Inventario inv = new Inventario();
        inv.agregar(new Producto("Laptop", 800, 3));
        inv.agregar(new Producto("Mouse", 15, 20));
        System.out.println(inv.valorTotal());
        System.out.println(inv.masCaro().nombre);
    }
}

// --- RESULTADO ESPERADO ---
// 2700.0
// Laptop

// Java · JV4 · Java moderno: records, sealed y pattern matching
//
// EXPLICADO FÁCIL:
// Java ha adelgazado: lo que antes exigía 40 líneas de código ahora se escribe en una.
// Un record es una ficha de datos inmutable que Java rellena sola.
//
// FÓRMULAS / SINTAXIS:
//   record
//   sealed … permits
//   instanceof con patrón
//   switch con patrones
//   var
//   """ bloques de texto

public class Main {
    sealed interface Figura permits Circulo, Rectangulo {}
    record Circulo(double r) implements Figura {}
    record Rectangulo(double b, double h) implements Figura {}

    static double area(Figura f) {
        return switch (f) {
            case Circulo c -> Math.PI * c.r() * c.r();
            case Rectangulo r -> r.b() * r.h();
        };
    }
    public static void main(String[] args) {
        var figuras = java.util.List.of(new Circulo(1), new Rectangulo(3, 4));
        for (var f : figuras) System.out.printf("%s -> %.2f%n", f, area(f));
        Object o = "hola";
        if (o instanceof String s && s.length() == 4) System.out.println(s.toUpperCase());
    }
}

// --- RESULTADO ESPERADO ---
// Circulo[r=1.0] -> 3.14
// Rectangulo[b=3.0, h=4.0] -> 12.00
// HOLA

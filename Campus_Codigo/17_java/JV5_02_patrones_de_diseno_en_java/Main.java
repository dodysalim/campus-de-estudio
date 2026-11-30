// Java · JV5 · Patrones de diseño en Java
//
// EXPLICADO FÁCIL:
// Los patrones son recetas probadas. Builder es armar una pizza paso a paso, Factory
// es pedir al restaurante sin saber cómo la hace, Observer es suscribirte a las
// novedades.
//
// FÓRMULAS / SINTAXIS:
//   Factory
//   Builder
//   Singleton
//   Adapter
//   Decorator
//   Strategy
//   Observer
//   Template Method

import java.util.function.*;

public class Main {
    static class Pedido {
        final String cliente; final double total; final boolean urgente;
        private Pedido(Builder b) { cliente = b.cliente; total = b.total; urgente = b.urgente; }
        static class Builder {
            String cliente; double total; boolean urgente;
            Builder cliente(String c) { cliente = c; return this; }
            Builder total(double t) { total = t; return this; }
            Builder urgente(boolean u) { urgente = u; return this; }
            Pedido build() { return new Pedido(this); }
        }
        public String toString() { return cliente + " $" + total + (urgente ? " (urgente)" : ""); }
    }
    public static void main(String[] args) {
        Pedido p = new Pedido.Builder().cliente("Ana").total(120).urgente(true).build();
        System.out.println(p);
        Function<Double, Double> iva = x -> x * 1.15;
        Function<Double, Double> descuento = x -> x * 0.9;
        System.out.println(iva.andThen(descuento).apply(100.0));
    }
}

// --- RESULTADO ESPERADO ---
// Ana $120.0 (urgente)
// 103.49999999999999

// Java · JV2 · Métodos
//
// EXPLICADO FÁCIL:
// Un método es una receta con nombre dentro de la clase: la escribes una vez y la
// llamas cuando la necesites. Le das ingredientes (parámetros) y puede devolverte un
// resultado.
//
// FÓRMULAS / SINTAXIS:
//   tipo nombre(tipo p, …) { return …; }
//   void
//   sobrecarga
//   static

public class Main {
    static int sumar(int a, int b) {
        return a + b;
    }
    static double sumar(double a, double b) {
        return a + b;
    }
    static void saludar(String nombre) {
        System.out.println("Hola, " + nombre);
    }
    public static void main(String[] args) {
        System.out.println(sumar(2, 3));
        System.out.println(sumar(1.5, 2.5));
        saludar("Ana");
    }
}

// --- RESULTADO ESPERADO ---
// 5
// 4.0
// Hola, Ana

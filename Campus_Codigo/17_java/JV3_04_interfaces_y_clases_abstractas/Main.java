// Java · JV3 · Interfaces y clases abstractas
//
// EXPLICADO FÁCIL:
// Una interfaz es un contrato: 'todo el que firme esto promete saber nadar'. No dice
// cómo, solo qué. Una clase abstracta es un plano incompleto: ya trae partes hechas y
// deja otras para que las terminen los hijos.
//
// FÓRMULAS / SINTAXIS:
//   interface X { void m(); }
//   class A implements X
//   abstract class B
//   métodos default

interface Figura {
    double area();
}
class Circulo implements Figura {
    double r;
    Circulo(double r) { this.r = r; }
    public double area() { return Math.PI * r * r; }
}
class Rectangulo implements Figura {
    double b, h;
    Rectangulo(double b, double h) { this.b = b; this.h = h; }
    public double area() { return b * h; }
}

public class Main {
    public static void main(String[] args) {
        Figura[] fs = { new Circulo(1), new Rectangulo(3, 4) };
        for (Figura f : fs) System.out.printf("%.2f%n", f.area());
    }
}

// --- RESULTADO ESPERADO ---
// 3.14
// 12.00

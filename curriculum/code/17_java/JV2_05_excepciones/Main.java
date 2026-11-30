// Java · JV2 · Excepciones
//
// EXPLICADO FÁCIL:
// Una excepción es un imprevisto, como que se acabe el gas mientras cocinas. try/catch
// es el plan de emergencia: intentas cocinar, y si falla el gas, ejecutas el plan B
// sin que se queme la casa.
//
// FÓRMULAS / SINTAXIS:
//   try { } catch (Exception e) { } finally { }
//   throw new IllegalArgumentException("…")
//   throws

public class Main {
    static int dividir(int a, int b) {
        if (b == 0) throw new IllegalArgumentException("El divisor no puede ser 0");
        return a / b;
    }
    public static void main(String[] args) {
        try {
            System.out.println(dividir(10, 2));
            System.out.println(dividir(1, 0));
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        } finally {
            System.out.println("Fin");
        }
        try {
            Integer.parseInt("abc");
        } catch (NumberFormatException e) {
            System.out.println("No es un número");
        }
    }
}

// --- RESULTADO ESPERADO ---
// 5
// Error: El divisor no puede ser 0
// Fin
// No es un número

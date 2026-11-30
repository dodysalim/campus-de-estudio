// Java · JV3 · Encapsulamiento
//
// EXPLICADO FÁCIL:
// Encapsular es poner el dinero en una caja fuerte y dejar solo una ventanilla
// controlada: nadie mete la mano directo; todos usan depositar() y retirar(), que
// validan las reglas.
//
// FÓRMULAS / SINTAXIS:
//   private int x;
//   public int getX()
//   public void setX(int x)
//   validar en los setters

class Cuenta {
    private double saldo;
    public double getSaldo() { return saldo; }
    public void depositar(double monto) {
        if (monto <= 0) throw new IllegalArgumentException("Monto inválido");
        saldo += monto;
    }
    public boolean retirar(double monto) {
        if (monto > saldo) return false;
        saldo -= monto;
        return true;
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta c = new Cuenta();
        c.depositar(100);
        System.out.println(c.retirar(30));
        System.out.println(c.retirar(500));
        System.out.println(c.getSaldo());
    }
}

// --- RESULTADO ESPERADO ---
// true
// false
// 70.0

// Java · JV5 · SOLID y código limpio
//
// EXPLICADO FÁCIL:
// SOLID son cinco reglas para que el código sea como un juego de bloques: fácil de
// ampliar sin romper lo que ya funciona. Un senior las usa para que el sistema crezca
// sin dolor.
//
// FÓRMULAS / SINTAXIS:
//   S
//   O
//   L
//   I
//   D
//   DRY
//   KISS
//   YAGNI
//   nombres claros
//   métodos cortos

interface Notificador {
    void enviar(String mensaje);
}
class Correo implements Notificador {
    public void enviar(String m) { System.out.println("Correo: " + m); }
}
class Sms implements Notificador {
    public void enviar(String m) { System.out.println("SMS: " + m); }
}
class Pedidos {
    private final Notificador notificador;
    Pedidos(Notificador n) { this.notificador = n; }
    void crear() { notificador.enviar("Pedido creado"); }
}
public class Main {
    public static void main(String[] args) {
        new Pedidos(new Correo()).crear();
        new Pedidos(new Sms()).crear();
    }
}

// --- RESULTADO ESPERADO ---
// Correo: Pedido creado
// SMS: Pedido creado

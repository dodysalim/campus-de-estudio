// Java · JV3 · Herencia y polimorfismo
//
// EXPLICADO FÁCIL:
// La herencia es como en una familia: el hijo hereda rasgos y puede agregar los suyos.
// El polimorfismo es que todos los animales saben 'hacer sonido', pero cada uno lo
// hace a su manera.
//
// FÓRMULAS / SINTAXIS:
//   class Hija extends Padre
//   @Override
//   super(…)
//   Padre p = new Hija();

class Animal {
    String nombre;
    Animal(String nombre) { this.nombre = nombre; }
    String sonido() { return "..."; }
}
class Perro extends Animal {
    Perro(String n) { super(n); }
    @Override String sonido() { return "Guau"; }
}
class Gato extends Animal {
    Gato(String n) { super(n); }
    @Override String sonido() { return "Miau"; }
}

public class Main {
    public static void main(String[] args) {
        Animal[] zoo = { new Perro("Rex"), new Gato("Misu"), new Animal("Bicho") };
        for (Animal a : zoo) System.out.println(a.nombre + ": " + a.sonido());
    }
}

// --- RESULTADO ESPERADO ---
// Rex: Guau
// Misu: Miau
// Bicho: ...

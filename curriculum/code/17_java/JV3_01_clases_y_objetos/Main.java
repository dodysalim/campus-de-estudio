// Java · JV3 · Clases y objetos
//
// EXPLICADO FÁCIL:
// Una clase es el plano de una casa; los objetos son las casas construidas con ese
// plano. El plano define cuántos cuartos hay (atributos) y qué se puede hacer
// (métodos); cada casa tiene sus propios muebles.
//
// FÓRMULAS / SINTAXIS:
//   class Nombre { atributos; Nombre(params) { this.x = x; } métodos }
//   new Nombre(…)
//   this
//   toString()

class Libro {
    String titulo;
    int paginas;
    Libro(String titulo, int paginas) {
        this.titulo = titulo;
        this.paginas = paginas;
    }
    public String toString() {
        return titulo + " (" + paginas + " págs.)";
    }
}

public class Main {
    public static void main(String[] args) {
        Libro l1 = new Libro("Don Quijote", 863);
        Libro l2 = new Libro("Cumandá", 180);
        System.out.println(l1);
        System.out.println(l2.titulo);
    }
}

// --- RESULTADO ESPERADO ---
// Don Quijote (863 págs.)
// Cumandá

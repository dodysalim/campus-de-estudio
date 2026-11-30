// Java · JV4 · Entrada/salida de archivos y fechas
//
// EXPLICADO FÁCIL:
// Leer y escribir archivos es como abrir y cerrar cuadernos. try-with-resources
// garantiza que se cierren solos, aunque ocurra un error.
//
// FÓRMULAS / SINTAXIS:
//   Files.readAllLines
//   Files.writeString
//   try (var r = …)
//   LocalDate
//   Duration
//   DateTimeFormatter

import java.nio.file.*;
import java.time.*;
import java.time.format.DateTimeFormatter;
import java.util.List;

public class Main {
    public static void main(String[] args) throws Exception {
        Path p = Files.createTempFile("notas", ".txt");
        Files.writeString(p, "pera\nmanzana\nuva\n");
        List<String> lineas = Files.readAllLines(p);
        System.out.println(lineas.size() + " líneas, la segunda es " + lineas.get(1));
        try (var s = Files.lines(p)) {
            System.out.println(s.filter(l -> l.length() > 3).count());
        }
        Files.delete(p);
        LocalDate f = LocalDate.of(2026, 3, 1);
        System.out.println(f.plusDays(45).format(DateTimeFormatter.ofPattern("dd/MM/yyyy")));
        System.out.println(Period.between(f, LocalDate.of(2026, 10, 19)));
    }
}

// --- RESULTADO ESPERADO ---
// 3 líneas, la segunda es manzana
// 2
// 15/04/2026
// P7M18D

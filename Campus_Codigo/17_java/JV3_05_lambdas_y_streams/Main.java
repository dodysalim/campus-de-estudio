// Java · JV3 · Lambdas y Streams
//
// EXPLICADO FÁCIL:
// Un stream es una cinta transportadora de datos con estaciones: en una filtras, en
// otra transformas y al final resumes. Una lambda es la instrucción corta que le das a
// cada estación.
//
// FÓRMULAS / SINTAXIS:
//   x -> x * 2
//   list.stream()
//   .filter(…)
//   .map(…)
//   .collect(Collectors.toList())
//   .sum()

import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5, 6);
        List<Integer> cuadradosPares = nums.stream()
            .filter(n -> n % 2 == 0)
            .map(n -> n * n)
            .collect(Collectors.toList());
        System.out.println(cuadradosPares);
        System.out.println(nums.stream().mapToInt(n -> n).sum());
        List<String> nombres = List.of("Ana", "Luis", "Sofía");
        System.out.println(nombres.stream().map(String::toUpperCase).collect(Collectors.joining(", ")));
    }
}

// --- RESULTADO ESPERADO ---
// [4, 16, 36]
// 21
// ANA, LUIS, SOFÍA

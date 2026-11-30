// Java · JV4 · Concurrencia: hilos, ExecutorService y CompletableFuture
//
// EXPLICADO FÁCIL:
// Concurrencia es tener varios trabajadores haciendo tareas a la vez. Un
// ExecutorService es una agencia de empleo: le entregas tareas y ella decide qué
// trabajador las hace. CompletableFuture es una promesa de resultado futuro que puedes
// encadenar.
//
// FÓRMULAS / SINTAXIS:
//   ExecutorService
//   Future
//   CompletableFuture
//   synchronized
//   AtomicInteger
//   ConcurrentHashMap
//   hilos virtuales

import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(3);
        List<Future<Integer>> futuros = new ArrayList<>();
        for (int i = 1; i <= 4; i++) {
            final int n = i;
            futuros.add(pool.submit(() -> n * n));
        }
        int suma = 0;
        for (Future<Integer> f : futuros) suma += f.get();
        System.out.println("Suma de cuadrados: " + suma);
        AtomicInteger contador = new AtomicInteger();
        CountDownLatch espera = new CountDownLatch(100);
        for (int i = 0; i < 100; i++) pool.execute(() -> { contador.incrementAndGet(); espera.countDown(); });
        espera.await();
        System.out.println("Contador: " + contador.get());
        pool.shutdown();
        CompletableFuture<Integer> cf = CompletableFuture.supplyAsync(() -> 20).thenCombine(CompletableFuture.supplyAsync(() -> 22), Integer::sum);
        System.out.println(cf.get());
    }
}

// --- RESULTADO ESPERADO ---
// Suma de cuadrados: 30
// Contador: 100
// 42

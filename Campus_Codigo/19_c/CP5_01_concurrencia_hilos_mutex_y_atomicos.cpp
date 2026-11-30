// C++ · CP5 · Concurrencia: hilos, mutex y atómicos
//
// EXPLICADO FÁCIL:
// Varios cocineros en la misma cocina: si dos tocan la misma olla a la vez, sale un
// desastre. El mutex es el candado de la olla.
//
// FÓRMULAS / SINTAXIS:
//   std::thread
//   jthread
//   mutex
//   lock_guard
//   atomic
//   condition_variable
//   async
//   ThreadSanitizer

#include <atomic>
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>
int main() {
    std::atomic<int> a{0};
    int b = 0;
    std::mutex m;
    std::vector<std::thread> hs;
    for (int i = 0; i < 4; i++)
        hs.emplace_back([&] {
            for (int k = 0; k < 10000; k++) {
                a++;
                std::lock_guard<std::mutex> g(m);
                b++;
            }
        });
    for (auto& h : hs) h.join();
    std::cout << a << " " << b << "\n";
}

// --- RESULTADO ESPERADO ---
// 40000 40000

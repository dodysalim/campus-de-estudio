// C++ · CP5 · Rendimiento: caché, perfiles y optimización
//
// EXPLICADO FÁCIL:
// El procesador es veloz, pero la memoria es lenta. Programas rápidos recorren datos
// en orden y juntos, para que el procesador no espere.
//
// FÓRMULAS / SINTAXIS:
//   perf
//   Google Benchmark
//   localidad de caché
//   SoA / AoS
//   reserve
//   string_view
//   -O3
//   LTO
//   PGO

#include <chrono>
#include <iostream>
#include <vector>
int main() {
    const int N = 2000;
    std::vector<int> m(N * N, 1);
    long long s1 = 0, s2 = 0;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) s1 += m[i * N + j];
    for (int j = 0; j < N; j++) for (int i = 0; i < N; i++) s2 += m[i * N + j];
    std::cout << s1 << " " << s2 << "\n";
}

// --- RESULTADO ESPERADO ---
// 4000000 4000000

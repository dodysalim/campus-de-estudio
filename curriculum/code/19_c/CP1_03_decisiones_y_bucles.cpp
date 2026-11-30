// C++ · CP1 · Decisiones y bucles
//
// EXPLICADO FÁCIL:
// if decide el camino; for repite un número conocido de veces; while repite mientras
// algo sea cierto. Son las mismas ideas de siempre con llaves.
//
// FÓRMULAS / SINTAXIS:
//   if / else
//   switch
//   for (int i = 0; i < n; i++)
//   while
//   for (auto x : v)
//   && || !

int nota = 15;
if (nota >= 18) cout << "Excelente" << endl;
else if (nota >= 14) cout << "Aprobado" << endl;
else cout << "Reprobado" << endl;
for (int i = 1; i <= 5; i++) cout << i << " ";
cout << endl;
int suma = 0, n = 1;
while (n <= 5) { suma += n; n++; }
cout << "Suma = " << suma << endl;

// --- RESULTADO ESPERADO ---
// Aprobado
// 1 2 3 4 5
// Suma = 15

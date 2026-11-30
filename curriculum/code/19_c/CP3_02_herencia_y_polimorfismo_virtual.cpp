// C++ · CP3 · Herencia y polimorfismo (virtual)
//
// EXPLICADO FÁCIL:
// Un hijo hereda rasgos del padre. virtual permite que, aunque hables con el objeto a
// través del 'padre', se ejecute la versión del hijo verdadero: llamas 'animal' y
// responde el perro.
//
// FÓRMULAS / SINTAXIS:
//   class H : public P
//   virtual
//   override
//   virtual void f() = 0;
//   destructor virtual

#include <iostream>
#include <memory>
#include <vector>
using namespace std;
class Animal {
public:
    virtual string sonido() const { return "..."; }
    virtual ~Animal() = default;
};
class Perro : public Animal { public: string sonido() const override { return "Guau"; } };
class Gato : public Animal { public: string sonido() const override { return "Miau"; } };
int main() {
    vector<unique_ptr<Animal>> zoo;
    zoo.push_back(make_unique<Perro>());
    zoo.push_back(make_unique<Gato>());
    zoo.push_back(make_unique<Animal>());
    for (const auto& a : zoo) cout << a->sonido() << endl;
    return 0;
}

// --- RESULTADO ESPERADO ---
// Guau
// Miau
// ...

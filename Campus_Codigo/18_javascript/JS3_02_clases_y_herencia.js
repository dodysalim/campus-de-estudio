// JavaScript · JS3 · Clases y herencia
//
// EXPLICADO FÁCIL:
// Una clase es un molde para crear objetos parecidos, como el molde de galletas. La
// herencia permite crear un molde nuevo a partir de otro y agregarle detalles.
//
// FÓRMULAS / SINTAXIS:
//   class A { constructor() { } método() { } }
//   extends
//   super()
//   #privado
//   static

class Animal {
  constructor(nombre) { this.nombre = nombre; }
  hablar() { return `${this.nombre} hace un sonido`; }
}
class Perro extends Animal {
  hablar() { return `${this.nombre} dice Guau`; }
}
class Cuenta {
  #saldo = 0;
  depositar(m) { this.#saldo += m; }
  get saldo() { return this.#saldo; }
}
console.log(new Animal("Bicho").hablar());
console.log(new Perro("Rex").hablar());
const c = new Cuenta();
c.depositar(50);
console.log(c.saldo);

// --- RESULTADO ESPERADO ---
// Bicho hace un sonido
// Rex dice Guau
// 50

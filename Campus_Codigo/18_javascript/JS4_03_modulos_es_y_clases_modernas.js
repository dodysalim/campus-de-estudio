// JavaScript · JS4 · Módulos ES y clases modernas
//
// EXPLICADO FÁCIL:
// Los módulos son cajones separados con etiqueta: cada archivo exporta lo que quiere
// compartir e importa lo que necesita. Las clases son moldes para crear objetos
// parecidos.
//
// FÓRMULAS / SINTAXIS:
//   export / import
//   class
//   extends
//   super
//   #privado
//   static
//   getters

class Cuenta {
  #saldo = 0;
  constructor(titular) { this.titular = titular; }
  depositar(m) { if (m <= 0) throw new Error("monto inválido"); this.#saldo += m; return this; }
  get saldo() { return this.#saldo; }
  static desde(obj) { return new Cuenta(obj.titular); }
}
class Ahorro extends Cuenta {
  interes(p) { return this.saldo * p; }
}
const c = new Ahorro("Ana").depositar(1000);
console.log(c.saldo, c.interes(0.05));
console.log(c.saldo === 1000, c.hasOwnProperty("saldo"));

// --- RESULTADO ESPERADO ---
// 1000 50
// true false

// Java · JV5 · La JVM, memoria y rendimiento
//
// EXPLICADO FÁCIL:
// La JVM es el motor del auto. Un senior entiende cómo respira (memoria) y cómo se
// limpia (recolector de basura) para diagnosticar por qué el programa se pone lento o
// se queda sin memoria.
//
// FÓRMULAS / SINTAXIS:
//   heap / stack
//   GC (G1, ZGC)
//   -Xmx
//   JIT
//   JFR
//   jstack
//   JMH
//   fugas de memoria
//   consulta N+1

Diagnóstico típico (en la terminal):
java -Xms512m -Xmx2g -XX:+UseG1GC -jar app.jar
jcmd <pid> GC.heap_info        # estado del heap
jstack <pid>                   # hilos y bloqueos
jcmd <pid> JFR.start duration=60s filename=perfil.jfr

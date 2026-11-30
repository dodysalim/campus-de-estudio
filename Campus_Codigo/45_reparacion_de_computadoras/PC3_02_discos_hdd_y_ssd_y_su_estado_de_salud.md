**Reparación de Computadoras · PC3**

# PC3.2 · Discos HDD y SSD, y su estado de salud

### Explicado fácil
El disco guarda tu sistema y tus archivos. El SSD es mucho más rápido; el HDD es barato por GB, pero frágil si se golpea.

### Desarrollo
**HDD y SSD.**

| | HDD | SSD SATA | SSD NVMe |
|---|---|---|---|
| Velocidad típica | 80–160 MB/s | hasta ~550 MB/s | 1500–7000+ MB/s |
| Golpes | Frágil | Resistente | Resistente |
| Precio por GB | Bajo | Medio | Medio–alto |

**SMART** es el autodiagnóstico del disco. Si CrystalDiskInfo marca «precaución» o «malo», respalda ya.

**Señales de un HDD que muere:** clics repetidos, lentitud extrema, archivos que no abren. Un SSD falla a menudo de golpe, sin avisar.

**Regla 3-2-1:** tres copias, en dos tipos de medio, una fuera del lugar.

### Fórmulas y reglas

```
SMART
GPT/MBR
NTFS
regla de respaldo 3-2-1
```


### Otro ejemplo

```
Característica      HDD                  SSD SATA          SSD NVMe
------------------  -------------------  ----------------  -----------------
Velocidad típica    80–160 MB/s          Hasta ~550 MB/s   1500–7000+ MB/s
Golpes              Frágil               Resistente        Resistente
Precio por GB       Bajo                 Medio             Medio–alto
Ruido               Sí                   No                No
```

### Ejercicios
1. ¿Qué es SMART?
2. ¿Qué sistema de particiones usa UEFI?
3. ¿Qué es la regla 3-2-1?
4. ¿Cuál es más sensible a los golpes, el HDD o el SSD?

<details><summary>Ver respuestas</summary>

1. El autodiagnóstico del disco
2. GPT
3. 3 copias, 2 medios, 1 fuera del sitio
4. El HDD

</details>

### Pregunta de práctica
Un disco duro que hace 'clic clic' repetido indica…
- A) Que está nuevo
- B) Que necesita pasta térmica
- C) Que sobra RAM
- D) Posible falla mecánica: respaldar de inmediato

<details><summary>Ver respuesta</summary>

**D**. Es una señal clásica de cabezales dañados.

</details>

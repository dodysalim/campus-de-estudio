**Reparación de Computadoras · PC2**

# PC2.2 · Placa base, BIOS/UEFI y pila CMOS

### Explicado fácil
La placa es el esqueleto: define qué CPU, RAM y discos puedes usar. La BIOS/UEFI es el programa que la despierta.

### Desarrollo
**Placa base y BIOS/UEFI.** La placa fija qué CPU, RAM y discos puedes usar. La BIOS/UEFI es el programa que la inicia: se entra con una tecla (Supr, F2, F10 o Esc según marca).

**Qué se configura:** orden de arranque, modo SATA (AHCI), Secure Boot, virtualización, perfil XMP de la RAM, temperaturas.

**La pila CMOS (CR2032, 3 V)** guarda hora y configuración. Si la fecha vuelve sola a 2000 o 2010, cámbiala.

| Síntoma | Causa probable | Acción |
|---|---|---|
| No arranca desde USB | Orden de arranque | Cambiarlo en la BIOS |
| No ve el disco al instalar | Modo RAID/Intel RST | Cambiar a AHCI o cargar driver |
| Pitidos | Error de POST | Manual: RAM, video |
| Condensadores hinchados | Placa dañada | Reparar o cambiar placa |

**Precaución:** una actualización de BIOS interrumpida puede inutilizar la placa. Hazla solo si es necesaria, con UPS y siguiendo al fabricante.

### Fórmulas y reglas

```
BIOS/UEFI
pila CR2032
jumper CLR_CMOS
cuidado al actualizar
```


### Otro ejemplo

```
Síntoma                                  Causa probable            Acción
---------------------------------------  ------------------------  --------------------------
Fecha y hora vuelven a 2000 / 2010       Pila CMOS agotada         Cambiar CR2032
No arranca desde el USB                  Orden de arranque         Cambiarlo en la BIOS/UEFI
Se instala Windows pero no ve el disco   Modo SATA / RAID          Cambiar a AHCI o cargar driver
Pitidos al encender                      Error de POST             Ver manual: RAM, video
Condensadores hinchados                  Placa dañada              Reparar/cambiar la placa
```

### Ejercicios
1. ¿Cómo se entra a la BIOS?
2. ¿Qué síntoma da una pila CMOS agotada?
3. ¿Qué es el jumper CLR_CMOS?
4. ¿Qué riesgo tiene actualizar la BIOS?

<details><summary>Ver respuestas</summary>

1. Con una tecla al encender (Supr, F2, F10, Esc)
2. La fecha y hora se pierden
3. Un puente para restablecer la BIOS
4. Un corte de energía puede dañar la placa

</details>

### Pregunta de práctica
La pila CMOS sirve para…
- A) Mejorar la imagen
- B) Alimentar el disco
- C) Guardar la hora y configuración de la BIOS
- D) Enfriar el CPU

<details><summary>Ver respuesta</summary>

**C**. Es una pila de botón CR2032 de 3 V.

</details>

**Full Stack: Backend · BE1**

# BE1.1 · Cliente, servidor y el protocolo HTTP

### Explicado fácil
Como pedir comida por ventanilla: tú (cliente) haces un pedido con un formato; la cocina (servidor) responde con tu plato y una nota de estado.

### Desarrollo
El **cliente** (navegador, app) envía una **petición HTTP**: método (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), URL, cabeceras (*headers*) y a veces un cuerpo (*body*, normalmente JSON). El **servidor** responde con un **código de estado** (2xx éxito, 3xx redirección, 4xx error del cliente, 5xx error del servidor), cabeceras y cuerpo.

```
GET /usuarios/42 HTTP/1.1
Host: api.ejemplo.com
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json
{"id": 42, "nombre": "Ana"}
```

HTTPS cifra la comunicación; DNS traduce el nombre del sitio a una dirección IP.

### Fórmulas y reglas

```
petición: método + URL + headers + body
respuesta: código + headers + body
2xx / 4xx / 5xx
HTTPS
DNS
```


### Otro ejemplo

```
GET /api/productos/7 HTTP/1.1
Host: tienda.com
Authorization: Bearer <token>

→ 200 OK
Content-Type: application/json
{"id":7,"nombre":"Mouse","precio":15.0}
```

### Ejercicios
1. ¿Qué significa que HTTP no tiene estado?
2. ¿Qué hace DNS?
3. ¿Qué método crea un recurso?

<details><summary>Ver respuestas</summary>

1. Cada petición es independiente
2. Traduce dominios a IP
3. POST

</details>

### Pregunta de práctica
¿Qué familia de códigos indica un error del cliente?
- A) 3xx
- B) 4xx
- C) 5xx
- D) 2xx

<details><summary>Ver respuesta</summary>

**B**. Ej.: 400, 401, 404.

</details>

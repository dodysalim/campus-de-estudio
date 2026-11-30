**Ciencia de Datos · 16**

# 16.5 · Autenticación, autorización y ciberseguridad

### Explicado fácil
Autenticación es mostrar tu cédula en la entrada: demostrar quién eres. Autorización es la pulsera que dice a qué zonas puedes pasar. La ciberseguridad pone cerraduras, alarmas y cámaras para que nadie entre sin permiso.

### Explicación completa
Autenticación: verificar quién eres (contraseña, 2FA). Autorización: qué puedes hacer (roles). Buenas prácticas: guardar contraseñas con hash (bcrypt), usar HTTPS, validar entradas. Amenazas comunes (OWASP): inyección SQL, XSS, contraseñas débiles, phishing.


### Ejemplo

```
Nunca construyas SQL concatenando texto del usuario; usa consultas parametrizadas para evitar inyección SQL.
```

### Pregunta de práctica
Verificar la identidad de un usuario se llama:
- A) Autorización
- B) Autenticación
- C) Encriptación
- D) Indexación

<details><summary>Ver respuesta</summary>

**B**. Authentication = ¿quién eres?

</details>

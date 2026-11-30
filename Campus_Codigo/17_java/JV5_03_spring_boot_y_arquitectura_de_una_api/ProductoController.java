// Java · JV5 · Spring Boot y arquitectura de una API
//
// EXPLICADO FÁCIL:
// Spring Boot es una caja de herramientas completa para armar servicios web en Java
// con poca configuración: tú pones las reglas del negocio, él se encarga de arrancar
// el servidor, conectar partes y exponer la API.
//
// FÓRMULAS / SINTAXIS:
//   @SpringBootApplication
//   @RestController
//   @Service
//   @Repository
//   Spring Data JPA
//   @Valid
//   @ControllerAdvice
//   Actuator

@RestController
@RequestMapping("/api/productos")
class ProductoController {
    private final ProductoService servicio;
    ProductoController(ProductoService servicio) { this.servicio = servicio; }

    @GetMapping("/{id}")
    ProductoDto leer(@PathVariable Long id) {
        return servicio.buscar(id);
    }
    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    ProductoDto crear(@Valid @RequestBody ProductoDto dto) {
        return servicio.crear(dto);
    }
}

// --- RESULTADO ESPERADO ---
// GET /api/productos/1 → 200 {"id":1,"nombre":"Laptop","precio":800.0}
// POST /api/productos → 201 Created

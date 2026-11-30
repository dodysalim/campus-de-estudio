// Java · JV5 · Pruebas: JUnit 5 y Mockito
//
// EXPLICADO FÁCIL:
// Las pruebas automáticas son la red de seguridad del acróbata: te dejan atreverte a
// cambiar el código porque si algo se rompe, lo sabes enseguida. Mockito crea dobles
// de actuación para lo que no quieres usar de verdad.
//
// FÓRMULAS / SINTAXIS:
//   @Test
//   assertEquals
//   assertThrows
//   Mockito (when / verify)
//   Testcontainers
//   JaCoCo
//   pirámide de pruebas

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class PedidoServiceTest {
    @Test
    void calculaTotalConEnvio() {
        Envios envios = mock(Envios.class);
        when(envios.costo("Quito")).thenReturn(5.0);
        PedidoService s = new PedidoService(envios);
        assertEquals(105.0, s.total(100.0, "Quito"));
        verify(envios).costo("Quito");
    }
    @Test
    void rechazaTotalesNegativos() {
        PedidoService s = new PedidoService(mock(Envios.class));
        assertThrows(IllegalArgumentException.class, () -> s.total(-1, "Quito"));
    }
}

// --- RESULTADO ESPERADO ---
// Resultado esperado al ejecutar mvn test: Tests run: 2, Failures: 0, Errors: 0

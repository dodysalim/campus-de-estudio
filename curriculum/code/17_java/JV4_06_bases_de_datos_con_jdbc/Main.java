// Java · JV4 · Bases de datos con JDBC
//
// EXPLICADO FÁCIL:
// JDBC es el teléfono con el que Java habla con las bases de datos. Se marca
// (conexión), se pregunta (sentencia) y se cuelga (cierre). Lo importante: usar
// PreparedStatement para no caer en inyecciones.
//
// FÓRMULAS / SINTAXIS:
//   Connection
//   PreparedStatement
//   ResultSet
//   setAutoCommit(false)
//   HikariCP
//   JPA / Hibernate

import java.sql.*;

public class Main {
    public static void main(String[] args) throws Exception {
        try (Connection con = DriverManager.getConnection("jdbc:postgresql://localhost:5432/tienda", "app", System.getenv("DB_CLAVE"))) {
            String sql = "SELECT nombre, precio FROM productos WHERE precio > ? ORDER BY precio";
            try (PreparedStatement ps = con.prepareStatement(sql)) {
                ps.setDouble(1, 50);
                try (ResultSet rs = ps.executeQuery()) {
                    while (rs.next()) System.out.println(rs.getString("nombre") + ": " + rs.getDouble("precio"));
                }
            }
        }
    }
}

// --- RESULTADO ESPERADO ---
// Laptop: 800.0
// Escritorio: 120.0
// Silla: 60.0  (según los datos de la base)

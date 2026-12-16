import sqlite3


class BaseDatos:

    def __init__(self):
        self.nombre_bd = "viajes_aventura.db"

    def conectar(self):
        conexion = sqlite3.connect(self.nombre_bd)
        conexion.execute("PRAGMA foreign_keys = ON")
        return conexion

    def crear_tablas(self):

        with self.conectar() as conexion:

            # Tabla de usuarios
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    correo TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    rol TEXT NOT NULL
                        CHECK(rol IN ('cliente', 'administrador'))
                )
            """)

            # Tabla de destinos
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS destinos (
                    id_destino INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    ubicacion TEXT NOT NULL,
                    tipo TEXT NOT NULL,
                    descripcion TEXT,
                    costo REAL NOT NULL,
                    imagen TEXT
                )
            """)

            # Tabla de paquetes turísticos
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS paquetes (
                    id_paquete INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    fecha_salida TEXT NOT NULL,
                    fecha_retorno TEXT NOT NULL,
                    costo_total REAL NOT NULL,
                    disponibilidad INTEGER NOT NULL
                )
            """)

            # Relación entre paquetes y destinos
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS paquete_destino (
                    id_paquete INTEGER NOT NULL,
                    id_destino INTEGER NOT NULL,

                    PRIMARY KEY (id_paquete, id_destino),

                    FOREIGN KEY (id_paquete)
                        REFERENCES paquetes(id_paquete),

                    FOREIGN KEY (id_destino)
                        REFERENCES destinos(id_destino)
                )
            """)

            # Tabla de reservas
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS reservas (
                    id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL,
                    id_paquete INTEGER NOT NULL,
                    fecha_reserva TEXT NOT NULL,
                    cantidad_personas INTEGER NOT NULL,
                    costo_total REAL NOT NULL,
                    estado TEXT NOT NULL,

                    FOREIGN KEY (id_usuario)
                        REFERENCES usuarios(id_usuario),

                    FOREIGN KEY (id_paquete)
                        REFERENCES paquetes(id_paquete)
                )
            """)

        print("Base de datos creada correctamente.")


if __name__ == "__main__":

    bd = BaseDatos()
    bd.crear_tablas()
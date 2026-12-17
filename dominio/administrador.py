from dominio.usuario import Usuario
from base_datos import BaseDatos


class Administrador(Usuario):

    def __init__(self, id_usuario, nombre, correo, password_hash):
        super().__init__(
            id_usuario,
            nombre,
            correo,
            password_hash,
            "administrador"
        )

        self.bd = BaseDatos()

    # REGISTRAR DESTINO
    def registrar_destino(
        self, nombre, ubicacion, tipo, descripcion, costo, imagen=""
    ):
        if not nombre.strip() or not ubicacion.strip():
            return False, "El nombre y la ubicación son obligatorios."

        if tipo not in ("Nacional", "Internacional"):
            return False, "El tipo debe ser Nacional o Internacional."

        try:
            costo = float(costo)

            if costo < 0:
                return False, "El costo no puede ser negativo."

            with self.bd.conectar() as conexion:
                conexion.execute("""
                    INSERT INTO destinos
                    (nombre, ubicacion, tipo, descripcion, costo, imagen)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    nombre, ubicacion, tipo,
                    descripcion, costo, imagen
                ))

            return True, "Destino registrado correctamente."

        except (ValueError, TypeError):
            return False, "Debes ingresar un costo válido."

    # MODIFICAR DESTINO
    def modificar_destino(
        self, id_destino, nombre, ubicacion,
        tipo, descripcion, costo, imagen=""
    ):
        if not nombre.strip() or not ubicacion.strip():
            return False, "El nombre y la ubicación son obligatorios."

        if tipo not in ("Nacional", "Internacional"):
            return False, "Tipo de destino inválido."

        try:
            costo = float(costo)

            if costo < 0:
                return False, "El costo no puede ser negativo."

            with self.bd.conectar() as conexion:
                cursor = conexion.execute("""
                    UPDATE destinos
                    SET nombre = ?,
                        ubicacion = ?,
                        tipo = ?,
                        descripcion = ?,
                        costo = ?,
                        imagen = ?
                    WHERE id_destino = ?
                """, (
                    nombre, ubicacion, tipo,
                    descripcion, costo, imagen,
                    id_destino
                ))

                if cursor.rowcount == 0:
                    return False, "El destino no existe."

            return True, "Destino modificado correctamente."

        except (ValueError, TypeError):
            return False, "Debes ingresar un costo válido."

    # ELIMINAR DESTINO
    def eliminar_destino(self, id_destino):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                DELETE FROM destinos
                WHERE id_destino = ?
            """, (id_destino,))

            if cursor.rowcount == 0:
                return False, "El destino no existe."

        return True, "Destino eliminado correctamente."

    # CONSULTAR DESTINOS
    def consultar_destinos(self):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT *
                FROM destinos
                ORDER BY nombre
            """)

            return cursor.fetchall()

    # CREAR PAQUETE TURÍSTICO
    def crear_paquete(
        self, nombre, fecha_salida,
        fecha_retorno, costo_total, disponibilidad
    ):
        if not nombre.strip():
            return False, "Debes ingresar el nombre del paquete."

        try:
            costo_total = float(costo_total)
            disponibilidad = int(disponibilidad)

            if costo_total < 0 or disponibilidad < 0:
                return False, "El costo y los cupos no pueden ser negativos."

            with self.bd.conectar() as conexion:
                cursor = conexion.execute("""
                    INSERT INTO paquetes
                    (
                        nombre,
                        fecha_salida,
                        fecha_retorno,
                        costo_total,
                        disponibilidad
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    nombre,
                    fecha_salida,
                    fecha_retorno,
                    costo_total,
                    disponibilidad
                ))

                id_paquete = cursor.lastrowid

            return True, f"Paquete creado correctamente. ID: {id_paquete}"

        except (ValueError, TypeError):
            return False, "Costo o disponibilidad inválidos."

    # MODIFICAR PAQUETE
    def modificar_paquete(
        self, id_paquete, nombre, fecha_salida,
        fecha_retorno, costo_total, disponibilidad
    ):
        try:
            costo_total = float(costo_total)
            disponibilidad = int(disponibilidad)

            if costo_total < 0 or disponibilidad < 0:
                return False, "El costo y los cupos no pueden ser negativos."

            with self.bd.conectar() as conexion:
                cursor = conexion.execute("""
                    UPDATE paquetes
                    SET nombre = ?,
                        fecha_salida = ?,
                        fecha_retorno = ?,
                        costo_total = ?,
                        disponibilidad = ?
                    WHERE id_paquete = ?
                """, (
                    nombre,
                    fecha_salida,
                    fecha_retorno,
                    costo_total,
                    disponibilidad,
                    id_paquete
                ))

                if cursor.rowcount == 0:
                    return False, "El paquete no existe."

            return True, "Paquete modificado correctamente."

        except (ValueError, TypeError):
            return False, "Costo o disponibilidad inválidos."

    # CONSULTAR PAQUETES
    def consultar_paquetes(self):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT *
                FROM paquetes
                ORDER BY fecha_salida
            """)

            return cursor.fetchall()

    # CONSULTAR RESERVAS DE CLIENTES
    def consultar_reservas(self):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT
                    r.id_reserva,
                    u.nombre AS cliente,
                    p.nombre AS paquete,
                    r.fecha_reserva,
                    r.cantidad_personas,
                    r.costo_total,
                    r.estado
                FROM reservas r
                INNER JOIN usuarios u
                    ON r.id_usuario = u.id_usuario
                INNER JOIN paquetes p
                    ON r.id_paquete = p.id_paquete
                ORDER BY r.fecha_reserva DESC
            """)

            return cursor.fetchall()

        
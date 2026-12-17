from dominio.usuario import Usuario
from bd.base_datos import BaseDatos


class Cliente(Usuario):

    def __init__(self, id_usuario, nombre, correo, password_hash):
        super().__init__(
            id_usuario,
            nombre,
            correo,
            password_hash,
            "cliente"
        )

        self.bd = BaseDatos()

    def consultar_destinos(self):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT id_destino, nombre, ubicacion,
                       descripcion, costo
                FROM destinos
                ORDER BY nombre
            """)

            destinos = cursor.fetchall()

        return destinos

    def consultar_paquetes(self):

        with self.bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT id_paquete, nombre,
                       fecha_salida, fecha_retorno,
                       costo_total, disponibilidad
                FROM paquetes
                WHERE disponibilidad > 0
                ORDER BY fecha_salida
            """)

            paquetes = cursor.fetchall()

        return paquetes

    def realizar_reserva(self, id_paquete, cantidad_personas):

        if cantidad_personas <= 0:
            return False, "La cantidad de personas debe ser mayor que cero."

        try:
            with self.bd.conectar() as conexion:

                cursor = conexion.execute("""
                    SELECT costo_total, disponibilidad
                    FROM paquetes
                    WHERE id_paquete = ?
                """, (id_paquete,))

                paquete = cursor.fetchone()

                if paquete is None:
                    return False, "El paquete turístico no existe."

                costo, disponibilidad = paquete

                if cantidad_personas > disponibilidad:
                    return False, "No hay suficientes cupos disponibles."

                precio_total = costo * cantidad_personas

                from datetime import datetime

                conexion.execute("""
                    INSERT INTO reservas (
                        id_usuario,
                        id_paquete,
                        fecha_reserva,
                        cantidad_personas,
                        costo_total,
                        estado
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    self.id_usuario,
                    id_paquete,
                    datetime.now().isoformat(timespec="seconds"),
                    cantidad_personas,
                    precio_total,
                    "activa"
                ))

                conexion.execute("""
                    UPDATE paquetes
                    SET disponibilidad = disponibilidad - ?
                    WHERE id_paquete = ?
                """, (
                    cantidad_personas,
                    id_paquete
                ))

            return True, "Reserva realizada correctamente."

        except Exception as error:
            return False, f"No se pudo registrar la reserva: {error}"

    def consultar_historial(self):

        with self.bd.conectar() as conexion:

            cursor = conexion.execute("""
                SELECT
                    r.id_reserva,
                    p.nombre,
                    p.fecha_salida,
                    p.fecha_retorno,
                    r.cantidad_personas,
                    r.costo_total,
                    r.estado
                FROM reservas r
                INNER JOIN paquetes p
                    ON r.id_paquete = p.id_paquete
                WHERE r.id_usuario = ?
                ORDER BY r.id_reserva DESC
            """, (self.id_usuario,))

            reservas = cursor.fetchall()

        return reservas
from bd.base_datos import BaseDatos


class Reserva:

    def __init__(
        self,
        id_reserva,
        id_usuario,
        id_paquete,
        fecha_reserva,
        cantidad_personas,
        costo_total,
        estado
    ):
        self.id_reserva = id_reserva
        self.id_usuario = id_usuario
        self.id_paquete = id_paquete
        self.fecha_reserva = fecha_reserva
        self.cantidad_personas = cantidad_personas
        self.costo_total = costo_total
        self.estado = estado

        self.bd = BaseDatos()

    def mostrar_informacion(self):
        return {
            "ID Reserva": self.id_reserva,
            "ID Usuario": self.id_usuario,
            "ID Paquete": self.id_paquete,
            "Fecha": self.fecha_reserva,
            "Personas": self.cantidad_personas,
            "Costo Total": self.costo_total,
            "Estado": self.estado
        }

    @staticmethod
    def consultar_reservas_cliente(id_usuario):

        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT
                    r.id_reserva,
                    p.nombre,
                    p.fecha_salida,
                    p.fecha_retorno,
                    r.fecha_reserva,
                    r.cantidad_personas,
                    r.costo_total,
                    r.estado
                FROM reservas r
                INNER JOIN paquetes p
                    ON r.id_paquete = p.id_paquete
                WHERE r.id_usuario = ?
                ORDER BY r.fecha_reserva DESC
            """, (id_usuario,))

            return cursor.fetchall()

    @staticmethod
    def modificar_reserva(
        id_reserva,
        id_usuario,
        nuevo_id_paquete,
        nueva_cantidad
    ):
        bd = BaseDatos()

        try:
            nueva_cantidad = int(nueva_cantidad)

            if nueva_cantidad <= 0:
                return False, "La cantidad debe ser mayor que cero."

            with bd.conectar() as conexion:

                conexion.execute("BEGIN IMMEDIATE")

                cursor = conexion.execute("""
                    SELECT id_paquete, cantidad_personas, estado
                    FROM reservas
                    WHERE id_reserva = ? AND id_usuario = ?
                """, (id_reserva, id_usuario))

                reserva = cursor.fetchone()

                if reserva is None:
                    return False, "La reserva no existe."

                id_paquete_anterior = reserva[0]
                cantidad_anterior = reserva[1]
                estado = reserva[2]

                if estado != "activa":
                    return False, "No puedes modificar una reserva cancelada."

                cursor = conexion.execute("""
                    SELECT costo_total, disponibilidad
                    FROM paquetes
                    WHERE id_paquete = ?
                """, (nuevo_id_paquete,))

                paquete = cursor.fetchone()

                if paquete is None:
                    return False, "El paquete seleccionado no existe."

                costo_unitario = paquete[0]
                cupos_disponibles = paquete[1]

                if nuevo_id_paquete == id_paquete_anterior:

                    diferencia = nueva_cantidad - cantidad_anterior

                    if diferencia > cupos_disponibles:
                        return False, "No hay suficientes cupos."

                    conexion.execute("""
                        UPDATE paquetes
                        SET disponibilidad = disponibilidad - ?
                        WHERE id_paquete = ?
                    """, (diferencia, nuevo_id_paquete))

                else:

                    if nueva_cantidad > cupos_disponibles:
                        return False, "No hay cupos en el nuevo paquete."

                    conexion.execute("""
                        UPDATE paquetes
                        SET disponibilidad = disponibilidad + ?
                        WHERE id_paquete = ?
                    """, (cantidad_anterior, id_paquete_anterior))

                    conexion.execute("""
                        UPDATE paquetes
                        SET disponibilidad = disponibilidad - ?
                        WHERE id_paquete = ?
                    """, (nueva_cantidad, nuevo_id_paquete))

                nuevo_total = costo_unitario * nueva_cantidad

                conexion.execute("""
                    UPDATE reservas
                    SET id_paquete = ?,
                        cantidad_personas = ?,
                        costo_total = ?
                    WHERE id_reserva = ? AND id_usuario = ?
                """, (
                    nuevo_id_paquete,
                    nueva_cantidad,
                    nuevo_total,
                    id_reserva,
                    id_usuario
                ))

            return True, "Reserva modificada correctamente."

        except (ValueError, TypeError):
            return False, "Debes ingresar una cantidad válida."

        except Exception as error:
            return False, f"Error al modificar la reserva: {error}"

    @staticmethod
    def cancelar_reserva(id_reserva, id_usuario):

        bd = BaseDatos()

        try:
            with bd.conectar() as conexion:

                conexion.execute("BEGIN IMMEDIATE")

                cursor = conexion.execute("""
                    SELECT id_paquete, cantidad_personas, estado
                    FROM reservas
                    WHERE id_reserva = ? AND id_usuario = ?
                """, (id_reserva, id_usuario))

                reserva = cursor.fetchone()

                if reserva is None:
                    return False, "La reserva no existe."

                id_paquete = reserva[0]
                cantidad_personas = reserva[1]
                estado = reserva[2]

                if estado == "cancelada":
                    return False, "La reserva ya está cancelada."

                conexion.execute("""
                    UPDATE reservas
                    SET estado = 'cancelada'
                    WHERE id_reserva = ? AND id_usuario = ?
                """, (id_reserva, id_usuario))

                conexion.execute("""
                    UPDATE paquetes
                    SET disponibilidad = disponibilidad + ?
                    WHERE id_paquete = ?
                """, (cantidad_personas, id_paquete))

            return True, "Reserva cancelada correctamente."

        except Exception as error:
            return False, f"Error al cancelar la reserva: {error}"


if __name__ == "__main__":
    print("VIAJES AVENTURA")
    print("Módulo de gestión de reservas")
    print("Archivo cargado correctamente.")
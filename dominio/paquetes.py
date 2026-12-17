from bd.base_datos import BaseDatos
from datetime import datetime


class PaqueteTuristico:

    def __init__(
        self,
        id_paquete,
        nombre,
        fecha_salida,
        fecha_retorno,
        costo_total,
        disponibilidad
    ):
        self.id_paquete = id_paquete
        self.nombre = nombre
        self.fecha_salida = fecha_salida
        self.fecha_retorno = fecha_retorno
        self.costo_total = costo_total
        self.disponibilidad = disponibilidad
        self.bd = BaseDatos()

    def mostrar_informacion(self):
        return {
            "ID": self.id_paquete,
            "Nombre": self.nombre,
            "Fecha de salida": self.fecha_salida,
            "Fecha de retorno": self.fecha_retorno,
            "Costo total": self.costo_total,
            "Disponibilidad": self.disponibilidad
        }

    @staticmethod
    def validar_fechas(fecha_salida, fecha_retorno):
        try:
            salida = datetime.strptime(
                fecha_salida, "%Y-%m-%d"
            ).date()

            retorno = datetime.strptime(
                fecha_retorno, "%Y-%m-%d"
            ).date()

            return retorno >= salida

        except ValueError:
            return False

    @staticmethod
    def asociar_destino(id_paquete, id_destino):
        bd = BaseDatos()

        try:
            with bd.conectar() as conexion:
                conexion.execute("""
                    INSERT INTO paquete_destino
                    (id_paquete, id_destino)
                    VALUES (?, ?)
                """, (id_paquete, id_destino))

            return True, "Destino asociado correctamente."

        except Exception as error:
            return False, str(error)

    @staticmethod
    def calcular_costo(id_paquete):
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT SUM(d.costo)
                FROM destinos d
                INNER JOIN paquete_destino pd
                    ON d.id_destino = pd.id_destino
                WHERE pd.id_paquete = ?
            """, (id_paquete,))

            resultado = cursor.fetchone()

        return resultado[0] if resultado[0] is not None else 0

    @staticmethod
    def actualizar_costo(id_paquete):
        bd = BaseDatos()

        costo = PaqueteTuristico.calcular_costo(
            id_paquete
        )

        with bd.conectar() as conexion:
            conexion.execute("""
                UPDATE paquetes
                SET costo_total = ?
                WHERE id_paquete = ?
            """, (costo, id_paquete))

        return costo

    @staticmethod
    def consultar_disponibilidad(id_paquete):
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT disponibilidad
                FROM paquetes
                WHERE id_paquete = ?
            """, (id_paquete,))

            resultado = cursor.fetchone()

        if resultado is None:
            return None

        return resultado[0]

    @staticmethod
    def consultar_paquetes():
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT
                    id_paquete,
                    nombre,
                    fecha_salida,
                    fecha_retorno,
                    costo_total,
                    disponibilidad
                FROM paquetes
                ORDER BY fecha_salida
            """)

            return cursor.fetchall()

    @staticmethod
    def consultar_destinos_paquete(id_paquete):
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT d.nombre, d.ubicacion, d.costo
                FROM destinos d
                INNER JOIN paquete_destino pd
                    ON d.id_destino = pd.id_destino
                WHERE pd.id_paquete = ?
            """, (id_paquete,))

            return cursor.fetchall()


if __name__ == "__main__":

    print("VIAJES AVENTURA")
    print("PAQUETES TURÍSTICOS")
    print("--------------------")

    paquetes = PaqueteTuristico.consultar_paquetes()

    if paquetes:
        for paquete in paquetes:
            print(f"ID: {paquete[0]}")
            print(f"Nombre: {paquete[1]}")
            print(f"Salida: {paquete[2]}")
            print(f"Retorno: {paquete[3]}")
            print(f"Costo: ${paquete[4]:,.0f}")
            print(f"Cupos: {paquete[5]}")
            print("--------------------")
    else:
        print("Todavía no hay paquetes registrados.")
        
from bd.base_datos import BaseDatos


class Destino:

    def __init__(
        self,
        id_destino,
        nombre,
        ubicacion,
        tipo,
        descripcion,
        costo,
        imagen=""
    ):
        self.id_destino = id_destino
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.tipo = tipo
        self.descripcion = descripcion
        self.costo = costo
        self.imagen = imagen

        self.bd = BaseDatos()

    def mostrar_informacion(self):
        return {
            "ID": self.id_destino,
            "Nombre": self.nombre,
            "Ubicación": self.ubicacion,
            "Tipo": self.tipo,
            "Descripción": self.descripcion,
            "Costo": self.costo,
            "Imagen": self.imagen
        }

    @staticmethod
    def consultar_destinos():
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT id_destino, nombre, ubicacion,
                       tipo, descripcion, costo, imagen
                FROM destinos
                ORDER BY nombre
            """)

            return cursor.fetchall()

    @staticmethod
    def buscar_destinos(nombre="", tipo="Todos", precio_maximo=None):
        bd = BaseDatos()

        consulta = """
            SELECT id_destino, nombre, ubicacion,
                   tipo, descripcion, costo, imagen
            FROM destinos
            WHERE LOWER(nombre) LIKE LOWER(?)
        """

        parametros = [f"%{nombre}%"]

        if tipo in ("Nacional", "Internacional"):
            consulta += " AND tipo = ?"
            parametros.append(tipo)

        if precio_maximo is not None:
            precio_maximo = float(precio_maximo)

            if precio_maximo < 0:
                raise ValueError(
                    "El precio máximo no puede ser negativo."
                )

            consulta += " AND costo <= ?"
            parametros.append(precio_maximo)

        consulta += " ORDER BY nombre"

        with bd.conectar() as conexion:
            cursor = conexion.execute(
                consulta,
                parametros
            )

            return cursor.fetchall()

    @staticmethod
    def consultar_destino_por_id(id_destino):
        bd = BaseDatos()

        with bd.conectar() as conexion:
            cursor = conexion.execute("""
                SELECT id_destino, nombre, ubicacion,
                       tipo, descripcion, costo, imagen
                FROM destinos
                WHERE id_destino = ?
            """, (id_destino,))

            return cursor.fetchone()


if __name__ == "__main__":

    print("VIAJES AVENTURA")
    print("Consulta de destinos turísticos")
    print("--------------------------------")

    destinos = Destino.consultar_destinos()

    if destinos:
        for destino in destinos:
            print(f"ID: {destino[0]}")
            print(f"Nombre: {destino[1]}")
            print(f"Ubicación: {destino[2]}")
            print(f"Tipo: {destino[3]}")
            print(f"Costo: ${destino[5]:,.0f}")
            print("--------------------------------")
    else:
        print("Todavía no hay destinos registrados.")
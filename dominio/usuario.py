class Usuario:

    def __init__(self, id_usuario, nombre, correo, password_hash, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.correo = correo
        self.password_hash = password_hash
        self.rol = rol

    def mostrar_informacion(self):
        print("INFORMACIÓN DEL USUARIO")
        print("-----------------------")
        print(f"ID: {self.id_usuario}")
        print(f"Nombre: {self.nombre}")
        print(f"Correo: {self.correo}")
        print(f"Rol: {self.rol}")

    def es_administrador(self):
        return self.rol == "administrador"

    def es_cliente(self):
        return self.rol == "cliente"

    def obtener_nombre(self):
        return self.nombre

    def obtener_correo(self):
        return self.correo

    def obtener_rol(self):
        return self.rol


if __name__ == "__main__":

    usuario_prueba = Usuario(
        1,
        "Usuario de prueba",
        "prueba@viajesaventura.cl",
        "hash_de_ejemplo",
        "cliente"
    )

    usuario_prueba.mostrar_informacion()
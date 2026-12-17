import sqlite3
from base_datos.base_datos import (
    encriptar_password,
    registrar_usuario_db,
    buscar_usuario_por_correo,
    actualizar_password_db,
)


class Autenticacion:

    @staticmethod
    def registrar_cliente(nombre: str, correo: str, password: str, confirmar: str) -> tuple[bool, str]:
        if not nombre or not correo or not password or not confirmar:
            return False, "Debes completar todos los campos."
        if len(password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres."
        if password != confirmar:
            return False, "Las contraseñas no coinciden."

        try:
            registrar_usuario_db(nombre, correo, password, rol="cliente")
            return True, "Cuenta creada con éxito. Ahora puedes iniciar sesión."
        except sqlite3.IntegrityError:
            return False, "Ya existe una cuenta registrada con ese correo."

    @staticmethod
    def iniciar_sesion(correo: str, password: str, rol_esperado: str) -> tuple[bool, dict | str]:
        if not correo or not password:
            return False, "Ingresa tu correo y contraseña."

        usuario = buscar_usuario_por_correo(correo)
        if not usuario:
            return False, "El correo no está registrado."

        if usuario["contrasena"] != encriptar_password(password):
            return False, "Contraseña incorrecta."

        if usuario["rol"] != rol_esperado:
            return False, f"Esta cuenta no tiene permisos de {rol_esperado}."

        return True, dict(usuario)

    @staticmethod
    def cambiar_password(usuario_actual: dict, actual: str, nueva: str, confirmar: str) -> tuple[bool, str]:
        if not actual or not nueva or not confirmar:
            return False, "Debes completar todos los campos."
        if encriptar_password(actual) != usuario_actual["contrasena"]:
            return False, "La contraseña actual es incorrecta."
        if len(nueva) < 6:
            return False, "La nueva contraseña debe tener al menos 6 caracteres."
        if nueva != confirmar:
            return False, "La nueva contraseña y su confirmación no coinciden."
        if nueva == actual:
            return False, "La nueva contraseña debe ser distinta a la actual."

        actualizar_password_db(usuario_actual["id"], nueva)
        usuario_actual["contrasena"] = encriptar_password(nueva)
        return True, "Contraseña actualizada correctamente."
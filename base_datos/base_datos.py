import sqlite3
import hashlib
from pathlib import Path
from datetime import datetime, timedelta

BASE_DIR = Path(__file__).resolve().parent
RUTA_DB = BASE_DIR / "viajes.db"
RUTA_SCHEMA = BASE_DIR / "esquema.sql"

def obtener_conexion():
    conexion = sqlite3.connect(RUTA_DB)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON;")
    return conexion


def encriptar_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def crear_tablas():
    with obtener_conexion() as conexion:
        with open(RUTA_SCHEMA, "r", encoding="utf-8") as archivo:
            conexion.executescript(archivo.read())

        # Administrador por defecto si no existe
        admin = conexion.execute(
            "SELECT id FROM usuarios WHERE correo = ?",
            ("admin@viajes.cl",)
        ).fetchone()
        if not admin:
            conexion.execute(
                "INSERT INTO usuarios (nombre, correo, contrasena, rol) VALUES (?, ?, ?, ?)",
                ("Administrador", "admin@viajes.cl", encriptar_password("admin123"), "administrador")
            )

        # Destinos de ejemplo si la tabla está vacía
        cantidad_destinos = conexion.execute("SELECT COUNT(*) FROM destinos").fetchone()[0]
        if cantidad_destinos == 0:
            destinos_iniciales = [
                ("brasil", "cristoredentor", "playa paradisiacas y cristo redendor", 850000),
                ("playa de carmen ", "México", "Playas paradisíacas del Caribe", 620000),
                ("paris", "torre eiffel", "historia ,arte y paris la ciudad del amor" , 480000),
                ("pucon", "chile", "Lagos, montañas y nieve", 390000),
                ("macchu pichu", "peru", "Historia, cultura y gastronomía", 890000),
                ("rapa nui", "chile", "Costa, montañas y cultura en el ombligo del mundo", 1250000),
            ]
            conexion.executemany(
                "INSERT INTO destinos (nombre, pais, descripcion, precio_base) VALUES (?, ?, ?, ?)",
                destinos_iniciales
            )

        conexion.commit()


# --- USUARIOS ---
def registrar_usuario_db(nombre: str, correo: str, password: str, rol: str = "cliente"):
    with obtener_conexion() as conexion:
        conexion.execute(
            "INSERT INTO usuarios (nombre, correo, contrasena, rol) VALUES (?, ?, ?, ?)",
            (nombre, correo, encriptar_password(password), rol)
        )
        conexion.commit()


def buscar_usuario_por_correo(correo: str):
    with obtener_conexion() as conexion:
        return conexion.execute(
            "SELECT * FROM usuarios WHERE correo = ?",
            (correo,)
        ).fetchone()


def actualizar_password_db(usuario_id: int, nueva_password: str):
    with obtener_conexion() as conexion:
        conexion.execute(
            "UPDATE usuarios SET contrasena = ? WHERE id = ?",
            (encriptar_password(nueva_password), usuario_id)
        )
        conexion.commit()


# --- DESTINOS ---
def listar_destinos_db():
    with obtener_conexion() as conexion:
        return conexion.execute("SELECT * FROM destinos").fetchall()


def actualizar_precio_destino_db(destino_id: int, nuevo_precio: float):
    with obtener_conexion() as conexion:
        conexion.execute(
            "UPDATE destinos SET precio_base = ? WHERE id = ?",
            (nuevo_precio, destino_id)
        )
        conexion.commit()


# --- PAQUETES (CRUD + PRECIOS + DESCUENTOS) ---
def listar_paquetes_db():
    with obtener_conexion() as conexion:
        return conexion.execute("""
            SELECT p.*, d.nombre AS destino_nombre
            FROM paquetes p
            LEFT JOIN destinos d ON p.destino_id = d.id
            ORDER BY p.id DESC
        """).fetchall()


def crear_paquete_db(nombre, destino_id, temporada, fecha_salida, duracion_dias, precio, descuento, promocion, condiciones, cupos):
    with obtener_conexion() as conexion:
        conexion.execute("""
            INSERT INTO paquetes (
                nombre, destino_id, temporada, fecha_salida, duracion_dias,
                precio, descuento, promocion, condiciones, cupos_disponibles
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (nombre, destino_id, temporada, fecha_salida, duracion_dias, precio, descuento, promocion, condiciones, cupos))
        conexion.commit()


def editar_paquete_db(paquete_id, nombre, temporada, fecha_salida, duracion_dias, precio, descuento, promocion, condiciones, cupos):
    with obtener_conexion() as conexion:
        conexion.execute("""
            UPDATE paquetes
            SET nombre = ?, temporada = ?, fecha_salida = ?, duracion_dias = ?,
                precio = ?, descuento = ?, promocion = ?, condiciones = ?, cupos_disponibles = ?
            WHERE id = ?
        """, (nombre, temporada, fecha_salida, duracion_dias, precio, descuento, promocion, condiciones, cupos, paquete_id))
        conexion.commit()


def eliminar_paquete_db(paquete_id: int) -> tuple[bool, str]:
    with obtener_conexion() as conexion:
        tiene_reservas = conexion.execute(
            "SELECT COUNT(*) FROM reservas WHERE paquete_id = ? AND estado != 'cancelada'",
            (paquete_id,)
        ).fetchone()[0]
        if tiene_reservas > 0:
            return False, "No se puede eliminar: existen reservas activas para este paquete."

        conexion.execute("DELETE FROM paquetes WHERE id = ?", (paquete_id,))
        conexion.commit()
        return True, "Paquete eliminado correctamente."


# --- RESERVAS (ANTI-SOBREVENTA + CANCELACIÓN / REPROGRAMACIÓN 48H) ---
def comprar_paquete_db(usuario_id: int, paquete_id: int, cantidad: int) -> tuple[bool, str]:
    if cantidad <= 0:
        return False, "La cantidad de pasajeros debe ser mayor a 0."

    with obtener_conexion() as conexion:
        paquete = conexion.execute("SELECT * FROM paquetes WHERE id = ?", (paquete_id,)).fetchone()
        if not paquete:
            return False, "El paquete no existe."

        # Actualización atómica para evitar sobreventa
        cursor = conexion.execute("""
            UPDATE paquetes
            SET cupos_disponibles = cupos_disponibles - ?
            WHERE id = ? AND cupos_disponibles >= ?
        """, (cantidad, paquete_id, cantidad))

        if cursor.rowcount == 0:
            return False, f"No hay suficientes cupos. Disponibles: {paquete['cupos_disponibles']}."

        precio_con_descuento = paquete["precio"] * (1 - paquete["descuento"] / 100)
        total = precio_con_descuento * cantidad
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M")

        conexion.execute("""
            INSERT INTO reservas (usuario_id, paquete_id, fecha_reserva, fecha_salida, cantidad_personas, total_pagado, estado)
            VALUES (?, ?, ?, ?, ?, ?, 'confirmada')
        """, (usuario_id, paquete_id, ahora, paquete["fecha_salida"], cantidad, total))
        conexion.commit()
        return True, f"¡Reserva confirmada! Total pagado: ${total:,.0f}"


def listar_reservas_usuario_db(usuario_id: int):
    with obtener_conexion() as conexion:
        return conexion.execute("""
            SELECT r.*, p.nombre AS paquete_nombre, d.nombre AS destino_nombre
            FROM reservas r
            LEFT JOIN paquetes p ON r.paquete_id = p.id
            LEFT JOIN destinos d ON p.destino_id = d.id
            WHERE r.usuario_id = ?
            ORDER BY r.id DESC
        """, (usuario_id,)).fetchall()


def esta_en_plazo_limite(fecha_salida_str: str, horas_limite: int = 48) -> bool:
    try:
        fecha_salida = datetime.strptime(fecha_salida_str, "%Y-%m-%d")
        return (fecha_salida - datetime.now()) >= timedelta(hours=horas_limite)
    except ValueError:
        return False


def cancelar_reserva_db(reserva_id: int, usuario_id: int) -> tuple[bool, str]:
    with obtener_conexion() as conexion:
        reserva = conexion.execute(
            "SELECT * FROM reservas WHERE id = ? AND usuario_id = ?",
            (reserva_id, usuario_id)
        ).fetchone()
        if not reserva:
            return False, "Reserva no encontrada."
        if reserva["estado"] == "cancelada":
            return False, "Esta reserva ya está cancelada."
        if not esta_en_plazo_limite(reserva["fecha_salida"], 48):
            return False, "Fuera de plazo: solo puedes cancelar hasta 48 horas antes de la salida."

        conexion.execute("UPDATE reservas SET estado = 'cancelada' WHERE id = ?", (reserva_id,))
        conexion.execute(
            "UPDATE paquetes SET cupos_disponibles = cupos_disponibles + ? WHERE id = ?",
            (reserva["cantidad_personas"], reserva["paquete_id"])
        )
        conexion.commit()
        return True, "Reserva cancelada. Los cupos han sido liberados."


def reprogramar_reserva_db(reserva_id: int, usuario_id: int, nueva_fecha: str) -> tuple[bool, str]:
    try:
        fecha_nueva_dt = datetime.strptime(nueva_fecha, "%Y-%m-%d")
        if fecha_nueva_dt <= datetime.now():
            return False, "La nueva fecha debe ser posterior a hoy."
    except ValueError:
        return False, "Formato inválido. Usa AAAA-MM-DD (ej: 2026-12-30)."

    with obtener_conexion() as conexion:
        reserva = conexion.execute(
            "SELECT * FROM reservas WHERE id = ? AND usuario_id = ?",
            (reserva_id, usuario_id)
        ).fetchone()
        if not reserva:
            return False, "Reserva no encontrada."
        if reserva["estado"] == "cancelada":
            return False, "No puedes reprogramar una reserva cancelada."
        if not esta_en_plazo_limite(reserva["fecha_salida"], 48):
            return False, "Fuera de plazo: solo puedes reprogramar hasta 48 horas antes de la salida."

        conexion.execute(
            "UPDATE reservas SET fecha_salida = ?, estado = 'reprogramada' WHERE id = ?",
            (nueva_fecha, reserva_id)
        )
        conexion.commit()
        return True, f"Reserva reprogramada para el {nueva_fecha}."
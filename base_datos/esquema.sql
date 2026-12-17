CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL UNIQUE,
    contrasena TEXT NOT NULL,
    rol TEXT NOT NULL CHECK(rol IN ('cliente', 'administrador'))
);

CREATE TABLE IF NOT EXISTS destinos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    pais TEXT NOT NULL,
    descripcion TEXT,
    precio_base REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS paquetes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    destino_id INTEGER NOT NULL,
    temporada TEXT NOT NULL DEFAULT 'Todo el año',
    fecha_salida TEXT NOT NULL,
    duracion_dias INTEGER NOT NULL,
    precio REAL NOT NULL,
    descuento REAL NOT NULL DEFAULT 0,
    promocion TEXT DEFAULT '',
    condiciones TEXT DEFAULT '',
    cupos_disponibles INTEGER NOT NULL,
    FOREIGN KEY (destino_id) REFERENCES destinos(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    paquete_id INTEGER NOT NULL,
    fecha_reserva TEXT NOT NULL,
    fecha_salida TEXT NOT NULL,
    cantidad_personas INTEGER NOT NULL,
    total_pagado REAL NOT NULL,
    estado TEXT NOT NULL DEFAULT 'confirmada' CHECK(estado IN ('confirmada', 'reprogramada', 'cancelada')),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (paquete_id) REFERENCES paquetes(id)
);

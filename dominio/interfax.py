import customtkinter as ctk
from tkinter import messagebox, simpledialog
from pathlib import Path
from PIL import Image
import os

from dominio.autenticacion import Autenticacion
from base_datos.base_datos import (
    listar_destinos_db,
    listar_paquetes_db,
    crear_paquete_db,
    editar_paquete_db,
    eliminar_paquete_db,
    comprar_paquete_db,
    listar_reservas_usuario_db,
    cancelar_reserva_db,
    reprogramar_reserva_db,
)

# COLORES DEL SISTEMA
LILA = "#A78BFA"
LILA_OSCURO = "#7C3AED"
MENTA = "#A7F3D0"
MENTA_OSCURO = "#059669"
BLANCO = "#FFFFFF"
FONDO = "#F8F7FC"
TEXTO = "#374151"
ROJO = "#DC2626"


class InterfazViajesAventura(ctk.CTk):

    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.title("Viajes Aventura: Explora el Mundo")
        self.geometry("1220x760")
        self.minsize(920, 620)
        self.configure(fg_color=FONDO)

        self.usuario_actual = None

        self.crear_estructura()
        self.mostrar_inicio()

    def crear_estructura(self):
        self.barra_superior = ctk.CTkFrame(self, height=80, fg_color=LILA_OSCURO, corner_radius=0)
        self.barra_superior.pack(side="top", fill="x")
        self.barra_superior.pack_propagate(False)

        ctk.CTkLabel(
            self.barra_superior, text="✈ VIAJES AVENTURA",
            font=("Arial", 26, "bold"), text_color=BLANCO
        ).pack(side="left", padx=30, pady=20)

        ctk.CTkLabel(
            self.barra_superior, text="Explora el Mundo",
            font=("Arial", 16), text_color=MENTA
        ).pack(side="left", padx=10)

        self.contenedor = ctk.CTkFrame(self, fg_color=FONDO)
        self.contenedor.pack(fill="both", expand=True)

        self.menu_lateral = ctk.CTkFrame(self.contenedor, width=240, fg_color="#EDE9FE", corner_radius=0)
        self.menu_lateral.pack(side="left", fill="y")
        self.menu_lateral.pack_propagate(False)

        self.area_contenido = ctk.CTkScrollableFrame(self.contenedor, fg_color=FONDO)
        self.area_contenido.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.crear_menu()

    def crear_boton_menu(self, texto, comando, color=LILA):
        ctk.CTkButton(
            self.menu_lateral, text=texto, command=comando,
            width=205, height=40, fg_color=color, hover_color=LILA_OSCURO,
            text_color=BLANCO, corner_radius=12, font=("Arial", 13, "bold")
        ).pack(pady=5, padx=15)

    def crear_menu(self):
        for widget in self.menu_lateral.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.menu_lateral, text="MENÚ PRINCIPAL",
            font=("Arial", 17, "bold"), text_color=LILA_OSCURO
        ).pack(pady=20)

        self.crear_boton_menu("🏠 Inicio", self.mostrar_inicio)
        self.crear_boton_menu("🌎 Destinos", self.mostrar_destinos)
        self.crear_boton_menu("✈ Paquetes", self.mostrar_paquetes)

        if self.usuario_actual is None:
            self.crear_boton_menu("🔐 Login Cliente", lambda: self.mostrar_login("cliente"))
            self.crear_boton_menu("📝 Registrarse", self.mostrar_registro)
            self.crear_boton_menu("🛡 Login Admin", lambda: self.mostrar_login("administrador"), color=MENTA_OSCURO)
        else:
            rol = self.usuario_actual["rol"]
            ctk.CTkLabel(
                self.menu_lateral,
                text=f"Sesión: {self.usuario_actual['nombre']}\n({rol.upper()})",
                font=("Arial", 12, "bold"), text_color=TEXTO
            ).pack(pady=(12, 4))

            if rol == "cliente":
                self.crear_boton_menu("🧾 Mis Reservas", self.mostrar_mis_reservas, color=MENTA_OSCURO)
            elif rol == "administrador":
                self.crear_boton_menu("⚙ Gestionar Paquetes", self.mostrar_gestion_paquetes, color=MENTA_OSCURO)

            self.crear_boton_menu("🔑 Cambiar contraseña", self.mostrar_cambiar_password)
            self.crear_boton_menu("🚪 Cerrar sesión", self.cerrar_sesion, color=ROJO)

    def limpiar_contenido(self):
        for widget in self.area_contenido.winfo_children():
            widget.destroy()


    def cargar_imagen(self, nombre_destino, tamaño=(200, 105)):
        nombre_limpio = nombre_destino.lower().replace(" ", "_")
        mapa_fotos = {
            "brasil": "cristo redendor",
            "mexico": "paya del carmen",
            "paris":"torre eiffel",
            "chile":"pucon",
            "peru":"macchu pichu",
            "chile":"Rapa Nui",
            
        }
        nombre_archivo = mapa_fotos.get(nombre_limpio, nombre_limpio)

        carpeta = Path(__file__).resolve().parent.parent / "imagenes"
        for ext in (".png", ".jpg", ".jpeg"):
            ruta = carpeta / f"{nombre_archivo}{ext}"
            if ruta.exists():
                img = Image.open(ruta)
                return ctk.CTkImage(light_image=img, dark_image=img, size=tamaño)
        return None
    

    def cargar_imagen(nombre_archivo):
        ruta_actual = os .path.diarname(os.path.abspath(__file__))
        ruta_raiz = os .path.dirname(ruta_actual)
        ruta_imagen = os.path.join(ruta_raiz,"imagenes", nombre_archivo)

        return ruta_imagen

    

    img = self.cargar_imagen(d["nombre"])
if img:
    ctk.CTkLabel(tarjeta, image=img, text="").pack(pady=(10, 5), padx=10)
else:
    ctk.CTkLabel(tarjeta, text="🌐", font=("Arial", 34)).pack(pady=10)

    clave = (
        str(nombre_destino)
        .lower()
        .replace("á", "a").replace("é", "e").replace("í", "i")
        .replace("ó", "o").replace("ú", "u")
    )

    # Busca cualquier archivo en dominio/imagenes que contenga el nombre del destino
    for archivo in carpeta_img.iterdir():
        if archivo.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            nombre_limpio = archivo.stem.lower()
            if clave in nombre_limpio or nombre_limpio.startswith(clave.replace(" ", "_")):
                try:
                    img = Image.open(archivo)
                    ctk_img = ctk.CTkImage(light_image=img, size=(180, 95))
                    if not hasattr(self, "_refs_imagenes"):
                        self._refs_imagenes = []
                    self._refs_imagenes.append(ctk_img)
                    return ctk_img
                except Exception as e:
                    print("ERROR IMG:", archivo, e)
                    return None
    return None

    # --- VISTAS PÚBLICAS ---
    def mostrar_inicio(self):
        self.limpiar_contenido()
        ctk.CTkLabel(
            self.area_contenido, text="¡Bienvenido a Viajes Aventura!",
            font=("Arial", 30, "bold"), text_color=LILA_OSCURO
        ).pack(pady=15)
        ctk.CTkLabel(
            self.area_contenido, text="Descubre destinos increíbles y comienza tu próxima aventura.",
            font=("Arial", 16), text_color=TEXTO
        ).pack(pady=5)
        ctk.CTkButton(
            self.area_contenido, text="Ver paquetes disponibles",
            command=self.mostrar_paquetes, width=230, height=42,
            fg_color=MENTA_OSCURO, hover_color=LILA_OSCURO, corner_radius=12
        ).pack(pady=15)
        self.mostrar_tarjetas_inicio()

    def mostrar_tarjetas_inicio(self):
        destinos = listar_destinos_db()
        if not destinos:
            ctk.CTkLabel(self.area_contenido, text="Próximamente encontrarás destinos turísticos.").pack(pady=20)
            return

        contenedor = ctk.CTkFrame(self.area_contenido, fg_color="transparent")
        contenedor.pack(fill="x", pady=10)

        for indice, d in enumerate(destinos[:6]):
            tarjeta = ctk.CTkFrame(
                contenedor, width=250, height=230,
                fg_color=BLANCO, corner_radius=18, border_width=2, border_color=MENTA
            )
            tarjeta.grid(row=indice // 3, column=indice % 3, padx=12, pady=12, sticky="nsew")

            img = self.cargar_imagen(d["nombre"])
            if img:
                ctk.CTkLabel(tarjeta, image=img, text="").pack(pady=(10, 5), padx=10)
            else:
                ctk.CTkLabel(tarjeta, text="🌎", font=("Arial", 34)).pack(pady=10)

            ctk.CTkLabel(tarjeta, text=d["nombre"], font=("Arial", 17, "bold"), text_color=LILA_OSCURO).pack(pady=2)
            ctk.CTkLabel(tarjeta, text=d["pais"], font=("Arial", 12), text_color=TEXTO).pack()
            ctk.CTkLabel(tarjeta, text=f"Desde ${d['precio_base']:,.0f}", font=("Arial", 14, "bold"), text_color=MENTA_OSCURO).pack(pady=6)

    def mostrar_destinos(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="🌎 Destinos Turísticos", font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=15)
        self.mostrar_tarjetas_inicio()

    def mostrar_paquetes(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="✈ Paquetes Turísticos", font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=15)

        paquetes = listar_paquetes_db()
        if not paquetes:
            ctk.CTkLabel(self.area_contenido, text="Todavía no hay paquetes publicados.", font=("Arial", 16)).pack(pady=20)
            return

        for p in paquetes:
            precio_final = p["precio"] * (1 - p["descuento"] / 100)
            tarjeta = ctk.CTkFrame(self.area_contenido, fg_color=BLANCO, corner_radius=15, border_width=1, border_color=MENTA)
            tarjeta.pack(fill="x", padx=20, pady=8)

            info = (
                f"✈ {p['nombre']} — Destino: {p['destino_nombre']} | Temporada: {p['temporada']}\n"
                f"📅 Salida: {p['fecha_salida']} | Duración: {p['duracion_dias']} días\n"
                f"💰 Precio: ${precio_final:,.0f} (Base: ${p['precio']:,.0f} | Descuento: {p['descuento']}%)\n"
                f"🎁 Promoción: {p['promocion'] or 'Ninguna'} | 👥 Cupos disponibles: {p['cupos_disponibles']}\n"
                f"📌 Condiciones: {p['condiciones'] or 'Estándar'}"
            )
            ctk.CTkLabel(tarjeta, text=info, font=("Arial", 13), text_color=TEXTO, justify="left").pack(side="left", padx=20, pady=15)

            if self.usuario_actual and self.usuario_actual["rol"] == "cliente":
                estado_btn = "normal" if p["cupos_disponibles"] > 0 else "disabled"
                texto_btn = "Comprar" if p["cupos_disponibles"] > 0 else "Agotado"
                ctk.CTkButton(
                    tarjeta, text=texto_btn, state=estado_btn,
                    fg_color=MENTA_OSCURO, width=120, height=38,
                    command=lambda pid=p["id"], nom=p["nombre"]: self.accion_comprar_paquete(pid, nom)
                ).pack(side="right", padx=20)

    def accion_comprar_paquete(self, paquete_id, nombre):
        cantidad = simpledialog.askinteger("Comprar Paquete", f"¿Cuántos pasajes para '{nombre}'?", minvalue=1, maxvalue=20)
        if not cantidad:
            return
        exito, msg = comprar_paquete_db(self.usuario_actual["id"], paquete_id, cantidad)
        if exito:
            messagebox.showinfo("Compra Exitosa", msg)
            self.mostrar_paquetes()
        else:
            messagebox.showerror("Sin disponibilidad", msg)

    # --- MIS RESERVAS (CLIENTE: CANCELAR / REPROGRAMAR) ---
    def mostrar_mis_reservas(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="🧾 Mis Reservas", font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=15)
        ctk.CTkLabel(self.area_contenido, text="Puedes cancelar o reprogramar hasta 48 horas antes de la fecha de salida.", font=("Arial", 12), text_color=TEXTO).pack(pady=(0, 10))

        reservas = listar_reservas_usuario_db(self.usuario_actual["id"])
        if not reservas:
            ctk.CTkLabel(self.area_contenido, text="Aún no tienes reservas registradas.", font=("Arial", 16)).pack(pady=20)
            return

        for r in reservas:
            tarjeta = ctk.CTkFrame(self.area_contenido, fg_color=BLANCO, corner_radius=15)
            tarjeta.pack(fill="x", padx=20, pady=8)

            info = (
                f"🔖 Reserva #{r['id']} — {r['paquete_nombre']} ({r['destino_nombre']})\n"
                f"📅 Fecha salida: {r['fecha_salida']} | Pasajeros: {r['cantidad_personas']}\n"
                f"💰 Total pagado: ${r['total_pagado']:,.0f} | Estado: {r['estado'].upper()}"
            )
            ctk.CTkLabel(tarjeta, text=info, font=("Arial", 13), text_color=TEXTO, justify="left").pack(side="left", padx=20, pady=15)

            if r["estado"] != "cancelada":
                panel_btns = ctk.CTkFrame(tarjeta, fg_color="transparent")
                panel_btns.pack(side="right", padx=15)
                ctk.CTkButton(
                    panel_btns, text="Reprogramar", width=115, fg_color=LILA_OSCURO,
                    command=lambda rid=r["id"]: self.accion_reprogramar(rid)
                ).pack(pady=3)
                ctk.CTkButton(
                    panel_btns, text="Cancelar", width=115, fg_color=ROJO,
                    command=lambda rid=r["id"]: self.accion_cancelar(rid)
                ).pack(pady=3)

    def accion_cancelar(self, reserva_id):
        if not messagebox.askyesno("Confirmar", "¿Seguro que deseas cancelar esta reserva?"):
            return
        exito, msg = cancelar_reserva_db(reserva_id, self.usuario_actual["id"])
        messagebox.showinfo("Resultado", msg) if exito else messagebox.showerror("No permitido", msg)
        self.mostrar_mis_reservas()

    def accion_reprogramar(self, reserva_id):
        nueva_fecha = simpledialog.askstring("Reprogramar", "Ingresa la nueva fecha de salida (AAAA-MM-DD):")
        if not nueva_fecha:
            return
        exito, msg = reprogramar_reserva_db(reserva_id, self.usuario_actual["id"], nueva_fecha.strip())
        messagebox.showinfo("Resultado", msg) if exito else messagebox.showerror("No permitido", msg)
        self.mostrar_mis_reservas()

    # --- 2 LOGINS SEPARADOS ---
    def mostrar_login(self, rol_esperado="cliente"):
        self.limpiar_contenido()
        titulo = "🔐 Login Cliente" if rol_esperado == "cliente" else "🛡 Login Administrador"
        ctk.CTkLabel(self.area_contenido, text=titulo, font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=20)

        if rol_esperado == "administrador":
            ctk.CTkLabel(self.area_contenido, text="Acceso por defecto: admin@viajes.cl / admin123", font=("Arial", 12), text_color=TEXTO).pack(pady=5)

        self.entrada_correo = ctk.CTkEntry(self.area_contenido, placeholder_text="Correo electrónico", width=350, height=45)
        self.entrada_correo.pack(pady=10)
        self.entrada_password = ctk.CTkEntry(self.area_contenido, placeholder_text="Contraseña", show="*", width=350, height=45)
        self.entrada_password.pack(pady=10)

        ctk.CTkButton(
            self.area_contenido, text="Ingresar",
            command=lambda: self.procesar_login(rol_esperado),
            fg_color=LILA_OSCURO if rol_esperado == "cliente" else MENTA_OSCURO, width=200, height=45
        ).pack(pady=20)

    def procesar_login(self, rol_esperado):
        exito, resultado = Autenticacion.iniciar_sesion(
            self.entrada_correo.get().strip(), self.entrada_password.get(), rol_esperado
        )
        if exito:
            self.usuario_actual = resultado
            self.crear_menu()
            messagebox.showinfo("Bienvenido", f"Hola, {resultado['nombre']}.")
            self.mostrar_inicio()
        else:
            messagebox.showerror("Error de acceso", resultado)

    # --- REGISTRO CLIENTE (DOBLE CONFIRMACIÓN) ---
    def mostrar_registro(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="📝 Crear Cuenta de Cliente", font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=20)

        self.entrada_nombre = ctk.CTkEntry(self.area_contenido, placeholder_text="Nombre completo", width=350, height=42)
        self.entrada_nombre.pack(pady=8)
        self.entrada_correo_registro = ctk.CTkEntry(self.area_contenido, placeholder_text="Correo electrónico", width=350, height=42)
        self.entrada_correo_registro.pack(pady=8)
        self.entrada_password_registro = ctk.CTkEntry(self.area_contenido, placeholder_text="Contraseña", show="*", width=350, height=42)
        self.entrada_password_registro.pack(pady=8)
        self.entrada_confirmar_password = ctk.CTkEntry(self.area_contenido, placeholder_text="Confirmar contraseña", show="*", width=350, height=42)
        self.entrada_confirmar_password.pack(pady=8)

        ctk.CTkButton(self.area_contenido, text="Registrarse", command=self.registrar_usuario, fg_color=MENTA_OSCURO, width=200, height=45).pack(pady=20)

    def registrar_usuario(self):
        exito, msg = Autenticacion.registrar_cliente(
            self.entrada_nombre.get().strip(), self.entrada_correo_registro.get().strip(),
            self.entrada_password_registro.get(), self.entrada_confirmar_password.get()
        )
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.mostrar_login("cliente")
        else:
            messagebox.showerror("Error", msg)

    # --- CAMBIAR CONTRASEÑA (DOBLE CONFIRMACIÓN) ---
    def mostrar_cambiar_password(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="🔑 Cambiar Contraseña", font=("Arial", 28, "bold"), text_color=LILA_OSCURO).pack(pady=20)

        self.entrada_pass_actual = ctk.CTkEntry(self.area_contenido, placeholder_text="Contraseña actual", show="*", width=350, height=42)
        self.entrada_pass_actual.pack(pady=8)
        self.entrada_pass_nueva = ctk.CTkEntry(self.area_contenido, placeholder_text="Nueva contraseña", show="*", width=350, height=42)
        self.entrada_pass_nueva.pack(pady=8)
        self.entrada_pass_nueva_confirmar = ctk.CTkEntry(self.area_contenido, placeholder_text="Confirmar nueva contraseña", show="*", width=350, height=42)
        self.entrada_pass_nueva_confirmar.pack(pady=8)

        ctk.CTkButton(self.area_contenido, text="Actualizar contraseña", command=self.procesar_cambio_password, fg_color=MENTA_OSCURO, width=220, height=45).pack(pady=20)

    def procesar_cambio_password(self):
        exito, msg = Autenticacion.cambiar_password(
            self.usuario_actual, self.entrada_pass_actual.get(),
            self.entrada_pass_nueva.get(), self.entrada_pass_nueva_confirmar.get()
        )
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.mostrar_inicio()
        else:
            messagebox.showerror("Error", msg)

    # --- PANEL ADMIN: CREAR, EDITAR Y ELIMINAR PAQUETES ---
    def mostrar_gestion_paquetes(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.area_contenido, text="⚙ Gestión de Paquetes Turísticos", font=("Arial", 26, "bold"), text_color=LILA_OSCURO).pack(pady=10)

        ctk.CTkButton(
            self.area_contenido, text="➕ Crear Nuevo Paquete",
            command=lambda: self.mostrar_formulario_paquete(None),
            fg_color=MENTA_OSCURO, width=220, height=40
        ).pack(pady=10)

        for p in listar_paquetes_db():
            fila = ctk.CTkFrame(self.area_contenido, fg_color=BLANCO, corner_radius=12)
            fila.pack(fill="x", padx=15, pady=6)
            texto = (
                f"{p['nombre']} ({p['destino_nombre']}) | Temporada: {p['temporada']}\n"
                f"Salida: {p['fecha_salida']} | Precio: ${p['precio']:,.0f} | Desc: {p['descuento']}% | Cupos: {p['cupos_disponibles']}"
            )
            ctk.CTkLabel(fila, text=texto, justify="left", text_color=TEXTO).pack(side="left", padx=15, pady=10)

            panel = ctk.CTkFrame(fila, fg_color="transparent")
            panel.pack(side="right", padx=10)
            ctk.CTkButton(panel, text="Editar", width=80, fg_color=LILA_OSCURO, command=lambda paq=p: self.mostrar_formulario_paquete(paq)).pack(side="left", padx=4)
            ctk.CTkButton(panel, text="Eliminar", width=80, fg_color=ROJO, command=lambda pid=p["id"]: self.accion_eliminar_paquete(pid)).pack(side="left", padx=4)

    def mostrar_formulario_paquete(self, paquete=None):
        self.limpiar_contenido()
        es_edicion = paquete is not None
        ctk.CTkLabel(
            self.area_contenido, text="✏ Editar Paquete" if es_edicion else "➕ Nuevo Paquete",
            font=("Arial", 26, "bold"), text_color=LILA_OSCURO
        ).pack(pady=12)

        destinos = listar_destinos_db()
        self.mapa_destinos = {f"{d['id']} - {d['nombre']}": d["id"] for d in destinos}

        def crear_campo(placeholder, valor=""):
            e = ctk.CTkEntry(self.area_contenido, placeholder_text=placeholder, width=380, height=36)
            if valor != "":
                e.insert(0, str(valor))
            e.pack(pady=5)
            return e

        e_nombre = crear_campo("Nombre del paquete", paquete["nombre"] if es_edicion else "")
        combo_dest = ctk.CTkComboBox(self.area_contenido, values=list(self.mapa_destinos.keys()), width=380, height=36)
        if not es_edicion:
            combo_dest.pack(pady=5)
        e_temp = crear_campo("Temporada (ej: Verano)", paquete["temporada"] if es_edicion else "")
        e_fecha = crear_campo("Fecha salida (AAAA-MM-DD)", paquete["fecha_salida"] if es_edicion else "")
        e_dias = crear_campo("Duración en días", paquete["duracion_dias"] if es_edicion else "")
        e_precio = crear_campo("Precio base", paquete["precio"] if es_edicion else "")
        e_desc = crear_campo("Descuento % (ej: 10)", paquete["descuento"] if es_edicion else "0")
        e_promo = crear_campo("Promoción (opcional)", paquete["promocion"] if es_edicion else "")
        e_cond = crear_campo("Condiciones (opcional)", paquete["condiciones"] if es_edicion else "")
        e_cupos = crear_campo("Cupos disponibles", paquete["cupos_disponibles"] if es_edicion else "")

        def guardar():
            try:
                nombre = e_nombre.get().strip()
                temp = e_temp.get().strip() or "Todo el año"
                fecha = e_fecha.get().strip()
                dias = int(e_dias.get())
                precio = float(e_precio.get())
                desc = float(e_desc.get() or 0)
                promo = e_promo.get().strip()
                cond = e_cond.get().strip()
                cupos = int(e_cupos.get())

                if not nombre or not fecha or dias <= 0 or precio <= 0 or cupos < 0 or not (0 <= desc <= 100):
                    raise ValueError()

                if es_edicion:
                    editar_paquete_db(paquete["id"], nombre, temp, fecha, dias, precio, desc, promo, cond, cupos)
                    messagebox.showinfo("Éxito", "Paquete actualizado correctamente.")
                else:
                    dest_id = self.mapa_destinos[combo_dest.get()]
                    crear_paquete_db(nombre, dest_id, temp, fecha, dias, precio, desc, promo, cond, cupos)
                    messagebox.showinfo("Éxito", "Paquete creado correctamente.")
                self.mostrar_gestion_paquetes()
            except ValueError:
                messagebox.showerror("Datos inválidos", "Revisa precios, fechas, cupos y que el descuento esté entre 0 y 100.")

        ctk.CTkButton(self.area_contenido, text="Guardar", command=guardar, fg_color=MENTA_OSCURO, width=200, height=42).pack(pady=15)
        ctk.CTkButton(self.area_contenido, text="Volver", command=self.mostrar_gestion_paquetes, fg_color=LILA, width=150, height=35).pack(pady=4)

    def accion_eliminar_paquete(self, paquete_id):
        if not messagebox.askyesno("Confirmar", "¿Seguro que deseas eliminar este paquete?"):
            return
        exito, msg = eliminar_paquete_db(paquete_id)
        messagebox.showinfo("Resultado", msg) if exito else messagebox.showerror("Error", msg)
        self.mostrar_gestion_paquetes()

    def cerrar_sesion(self):
        self.usuario_actual = None
        self.crear_menu()
        self.mostrar_inicio()


if __name__ == "__main__":
    app = InterfazViajesAventura()
    app.mainloop()

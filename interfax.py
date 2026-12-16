import customtkinter as ctk
from tkinter import messagebox

from Destino import Destino
from paquetes import PaqueteTuristico


# COLORES DEL SISTEMA
LILA = "#A78BFA"
LILA_OSCURO = "#7C3AED"
MENTA = "#A7F3D0"
MENTA_OSCURO = "#059669"
BLANCO = "#FFFFFF"
FONDO = "#F8F7FC"
TEXTO = "#374151"


class InterfazViajesAventura(ctk.CTk):

    def __init__(self):
        super().__init__()

        # CONFIGURACION GENERAL
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.title("Viajes Aventura: Explora el Mundo")
        self.geometry("1200x750")
        self.minsize(900, 600)

        self.configure(fg_color=FONDO)

        self.usuario_actual = None

        self.crear_estructura()
        self.mostrar_inicio()

    # ESTRUCTURA PRINCIPAL
    def crear_estructura(self):

        # BARRA SUPERIOR
        self.barra_superior = ctk.CTkFrame(
            self,
            height=80,
            fg_color=LILA_OSCURO,
            corner_radius=0
        )

        self.barra_superior.pack(
            side="top",
            fill="x"
        )

        self.barra_superior.pack_propagate(False)

        self.titulo = ctk.CTkLabel(
            self.barra_superior,
            text="✈ VIAJES AVENTURA",
            font=("Arial", 26, "bold"),
            text_color=BLANCO
        )

        self.titulo.pack(
            side="left",
            padx=30,
            pady=20
        )

        self.subtitulo = ctk.CTkLabel(
            self.barra_superior,
            text="Explora el Mundo",
            font=("Arial", 16),
            text_color=MENTA
        )

        self.subtitulo.pack(
            side="left",
            padx=10
        )

        # CONTENEDOR PRINCIPAL
        self.contenedor = ctk.CTkFrame(
            self,
            fg_color=FONDO
        )

        self.contenedor.pack(
            fill="both",
            expand=True
        )

        # MENU LATERAL
        self.menu_lateral = ctk.CTkFrame(
            self.contenedor,
            width=230,
            fg_color="#EDE9FE",
            corner_radius=0
        )

        self.menu_lateral.pack(
            side="left",
            fill="y"
        )

        self.menu_lateral.pack_propagate(False)

        # AREA CENTRAL
        self.area_contenido = ctk.CTkScrollableFrame(
            self.contenedor,
            fg_color=FONDO
        )

        self.area_contenido.pack(
            side="right",
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.crear_menu()

    # BOTONES DEL MENU
    def crear_boton_menu(self, texto, comando):

        boton = ctk.CTkButton(
            self.menu_lateral,
            text=texto,
            command=comando,
            width=190,
            height=45,
            fg_color=LILA,
            hover_color=LILA_OSCURO,
            text_color=BLANCO,
            corner_radius=12,
            font=("Arial", 14, "bold")
        )

        boton.pack(pady=8, padx=15)

    def crear_menu(self):

        for widget in self.menu_lateral.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.menu_lateral,
            text="MENÚ PRINCIPAL",
            font=("Arial", 17, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=25)

        self.crear_boton_menu(
            "🏠 Inicio",
            self.mostrar_inicio
        )

        self.crear_boton_menu(
            "🌎 Destinos",
            self.mostrar_destinos
        )

        self.crear_boton_menu(
            "✈ Paquetes",
            self.mostrar_paquetes
        )

        self.crear_boton_menu(
            "🔐 Iniciar sesión",
            self.mostrar_login
        )

        self.crear_boton_menu(
            "📝 Registrarse",
            self.mostrar_registro
        )

    # LIMPIAR PANTALLA
    def limpiar_contenido(self):

        for widget in self.area_contenido.winfo_children():
            widget.destroy()

    # PANTALLA DE INICIO
    def mostrar_inicio(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.area_contenido,
            text="¡Bienvenido a Viajes Aventura!",
            font=("Arial", 30, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=20)

        ctk.CTkLabel(
            self.area_contenido,
            text="Descubre destinos increíbles y comienza tu próxima aventura.",
            font=("Arial", 16),
            text_color=TEXTO,
            wraplength=650
        ).pack(pady=10)

        ctk.CTkButton(
            self.area_contenido,
            text="Explorar destinos",
            command=self.mostrar_destinos,
            width=220,
            height=45,
            fg_color=MENTA_OSCURO,
            hover_color=LILA_OSCURO,
            corner_radius=12
        ).pack(pady=25)

        self.mostrar_tarjetas_inicio()

    # TARJETAS DE DESTINOS
    def mostrar_tarjetas_inicio(self):

        destinos = Destino.consultar_destinos()

        if not destinos:

            ctk.CTkLabel(
                self.area_contenido,
                text="Próximamente encontrarás destinos turísticos.",
                font=("Arial", 16),
                text_color=TEXTO
            ).pack(pady=20)

            return

        contenedor = ctk.CTkFrame(
            self.area_contenido,
            fg_color="transparent"
        )

        contenedor.pack(fill="x", pady=15)

        for indice, destino in enumerate(destinos[:6]):

            tarjeta = ctk.CTkFrame(
                contenedor,
                width=240,
                height=190,
                fg_color=BLANCO,
                corner_radius=18,
                border_width=2,
                border_color=MENTA
            )

            tarjeta.grid(
                row=indice // 3,
                column=indice % 3,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            ctk.CTkLabel(
                tarjeta,
                text="🌎",
                font=("Arial", 32)
            ).pack(pady=8)

            ctk.CTkLabel(
                tarjeta,
                text=destino[1],
                font=("Arial", 17, "bold"),
                text_color=LILA_OSCURO
            ).pack(pady=5)

            ctk.CTkLabel(
                tarjeta,
                text=destino[2],
                font=("Arial", 12),
                text_color=TEXTO
            ).pack()

            ctk.CTkLabel(
                tarjeta,
                text=f"${destino[5]:,.0f}",
                font=("Arial", 15, "bold"),
                text_color=MENTA_OSCURO
            ).pack(pady=8)

    # PANTALLA DE DESTINOS
    def mostrar_destinos(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.area_contenido,
            text="🌎 Destinos Turísticos",
            font=("Arial", 28, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=20)

        self.mostrar_tarjetas_inicio()

    # PANTALLA DE PAQUETES
    def mostrar_paquetes(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.area_contenido,
            text="✈ Paquetes Turísticos",
            font=("Arial", 28, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=20)

        paquetes = PaqueteTuristico.consultar_paquetes()

        if not paquetes:

            ctk.CTkLabel(
                self.area_contenido,
                text="Todavía no hay paquetes registrados.",
                font=("Arial", 16)
            ).pack(pady=20)

            return

        for paquete in paquetes:

            tarjeta = ctk.CTkFrame(
                self.area_contenido,
                fg_color=BLANCO,
                corner_radius=15
            )

            tarjeta.pack(
                fill="x",
                padx=20,
                pady=10
            )

            informacion = (
                f"✈ {paquete[1]}\n"
                f"📅 Salida: {paquete[2]}\n"
                f"📅 Retorno: {paquete[3]}\n"
                f"💰 Precio: ${paquete[4]:,.0f}\n"
                f"👥 Cupos disponibles: {paquete[5]}"
            )

            ctk.CTkLabel(
                tarjeta,
                text=informacion,
                font=("Arial", 15),
                text_color=TEXTO,
                justify="left"
            ).pack(padx=20, pady=15)

    # PANTALLA DE INICIO DE SESION
    def mostrar_login(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.area_contenido,
            text="🔐 Iniciar Sesión",
            font=("Arial", 28, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=25)

        self.entrada_correo = ctk.CTkEntry(
            self.area_contenido,
            placeholder_text="Correo electrónico",
            width=350,
            height=45
        )

        self.entrada_correo.pack(pady=10)

        self.entrada_password = ctk.CTkEntry(
            self.area_contenido,
            placeholder_text="Contraseña",
            show="*",
            width=350,
            height=45
        )

        self.entrada_password.pack(pady=10)

        ctk.CTkButton(
            self.area_contenido,
            text="Iniciar sesión",
            command=self.iniciar_sesion,
            fg_color=LILA_OSCURO,
            width=200,
            height=45
        ).pack(pady=20)

    def iniciar_sesion(self):

        messagebox.showinfo(
            "Viajes Aventura",
            "El formulario está listo. "
            "En el siguiente paso conectaremos la autenticación."
        )

    # PANTALLA DE REGISTRO
    def mostrar_registro(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.area_contenido,
            text="📝 Crear Cuenta",
            font=("Arial", 28, "bold"),
            text_color=LILA_OSCURO
        ).pack(pady=25)

        self.entrada_nombre = ctk.CTkEntry(
            self.area_contenido,
            placeholder_text="Nombre completo",
            width=350,
            height=45
        )

        self.entrada_nombre.pack(pady=10)

        self.entrada_correo_registro = ctk.CTkEntry(
            self.area_contenido,
            placeholder_text="Correo electrónico",
            width=350,
            height=45
        )

        self.entrada_correo_registro.pack(pady=10)

        self.entrada_password_registro = ctk.CTkEntry(
            self.area_contenido,
            placeholder_text="Contraseña",
            show="*",
            width=350,
            height=45
        )

        self.entrada_password_registro.pack(pady=10)

        ctk.CTkButton(
            self.area_contenido,
            text="Registrarse",
            command=self.registrar_usuario,
            fg_color=MENTA_OSCURO,
            width=200,
            height=45
        ).pack(pady=20)

    def registrar_usuario(self):

        messagebox.showinfo(
            "Viajes Aventura",
            "El formulario está listo. "
            "En el siguiente paso conectaremos el registro."
        )


if __name__ == "__main__":

    aplicacion = InterfazViajesAventura()
    aplicacion.mainloop()
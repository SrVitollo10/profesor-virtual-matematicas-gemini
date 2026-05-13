import tkinter as tk
from tkinter import scrolledtext

from config import settings
from ui.chat_controller import ChatController


class AppWindow:

    def __init__(self):
        self.ventana = tk.Tk()
        self.configurar_ventana()
        self.crear_interfaz()

    def configurar_ventana(self):
        self.ventana.title(settings.APP_TITLE)
        self.ventana.geometry(
            f"{settings.WINDOW_WIDTH}x{settings.WINDOW_HEIGHT}"
        )
        self.ventana.resizable(
            settings.WINDOW_RESIZABLE,
            settings.WINDOW_RESIZABLE
        )
        self.ventana.configure(bg=settings.COLOR_FONDO)

    def crear_interfaz(self):
        self.crear_encabezado()
        self.crear_chat()
        self.crear_entrada()

        self.controller = ChatController(
            self.chat,
            self.entrada,
            self.boton_enviar
        )

        self.boton_enviar.config(command=self.controller.enviar_pregunta)
        self.boton_limpiar.config(command=self.controller.limpiar_chat)

        self.entrada.bind(
            "<Return>",
            lambda event: self.controller.enviar_pregunta()
        )

        self.controller.limpiar_chat()
        self.entrada.focus()

    def crear_encabezado(self):
        frame_header = tk.Frame(
            self.ventana,
            bg=settings.COLOR_FONDO
        )
        frame_header.pack(fill="x", padx=30, pady=(25, 10))

        titulo = tk.Label(
            frame_header,
            text=settings.APP_TITLE,
            font=settings.FONT_TITLE,
            bg=settings.COLOR_FONDO,
            fg=settings.COLOR_PRIMARIO
        )
        titulo.pack()

        subtitulo = tk.Label(
            frame_header,
            text="Haz preguntas de matemáticas y recibe explicaciones claras paso a paso.",
            font=settings.FONT_SUBTITLE,
            bg=settings.COLOR_FONDO,
            fg="#4b5563"
        )
        subtitulo.pack(pady=(8, 0))

    def crear_chat(self):
        frame_chat = tk.Frame(
            self.ventana,
            bg=settings.COLOR_SECUNDARIO,
            highlightbackground=settings.COLOR_BORDE,
            highlightthickness=1
        )
        frame_chat.pack(fill="both", expand=True, padx=30, pady=15)

        self.chat = scrolledtext.ScrolledText(
            frame_chat,
            wrap=tk.WORD,
            font=settings.FONT_CHAT,
            bg=settings.COLOR_SECUNDARIO,
            fg=settings.COLOR_TEXTO,
            padx=18,
            pady=15,
            relief="flat",
            borderwidth=0
        )
        self.chat.pack(fill="both", expand=True)

        self.configurar_estilos_chat()

    def configurar_estilos_chat(self):
        self.chat.tag_config(
            "usuario_titulo",
            font=("Segoe UI", 11, "bold"),
            foreground="#2563eb"
        )

        self.chat.tag_config(
            "usuario_mensaje",
            font=settings.FONT_CHAT,
            foreground=settings.COLOR_TEXTO,
            background=settings.COLOR_USUARIO,
            spacing1=6,
            spacing3=6
        )

        self.chat.tag_config(
            "bot_titulo",
            font=("Segoe UI", 11, "bold"),
            foreground=settings.COLOR_PRIMARIO
        )

        self.chat.tag_config(
            "bot_mensaje",
            font=settings.FONT_CHAT,
            foreground=settings.COLOR_TEXTO,
            spacing1=4,
            spacing3=4
        )

        self.chat.tag_config(
            "paso",
            font=settings.FONT_STEP,
            foreground=settings.COLOR_PASO,
            spacing1=10,
            spacing3=4
        )

        self.chat.tag_config(
            "resultado",
            font=settings.FONT_RESULT,
            foreground=settings.COLOR_RESULTADO,
            spacing1=12,
            spacing3=6
        )

        self.chat.tag_config(
            "separador",
            foreground="#e5e7eb"
        )

        self.chat.config(state="disabled")

    def crear_entrada(self):
        frame_input = tk.Frame(
            self.ventana,
            bg=settings.COLOR_FONDO
        )
        frame_input.pack(fill="x", padx=30, pady=(5, 25))

        self.entrada = tk.Entry(
            frame_input,
            font=settings.FONT_INPUT,
            bg="#ffffff",
            fg=settings.COLOR_TEXTO,
            relief="solid",
            borderwidth=1
        )
        self.entrada.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10,
            padx=(0, 10)
        )

        self.boton_enviar = tk.Button(
            frame_input,
            text="Preguntar",
            font=settings.FONT_BUTTON,
            bg=settings.COLOR_PRIMARIO,
            fg="white",
            activebackground="#4c1d95",
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        )
        self.boton_enviar.pack(
            side="left",
            ipadx=18,
            ipady=8
        )

        self.boton_limpiar = tk.Button(
            frame_input,
            text="Limpiar",
            font=("Segoe UI", 11),
            bg="#e5e7eb",
            fg="#111827",
            activebackground="#d1d5db",
            relief="flat",
            cursor="hand2"
        )
        self.boton_limpiar.pack(
            side="left",
            padx=(10, 0),
            ipadx=15,
            ipady=8
        )

    def ejecutar(self):
        self.ventana.mainloop()
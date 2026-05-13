from tkinter import messagebox

from services.gemini_service import preguntar_a_gemini
from logic.math_filter import es_pregunta_matematica


class ChatController:

    def __init__(self, chat, entrada, boton_enviar):

        self.chat = chat
        self.entrada = entrada
        self.boton_enviar = boton_enviar

    def agregar_mensaje(self, texto, remitente):

        self.chat.config(state="normal")

        if remitente == "usuario":

            self.chat.insert("end", "\nTú:\n", "usuario_titulo")
            self.chat.insert("end", texto + "\n", "usuario_mensaje")

        elif remitente == "bot":

            self.chat.insert("end", "\nProfesor:\n", "bot_titulo")

            lineas = texto.split("\n")

            for linea in lineas:

                linea = linea.strip()

                if linea.lower().startswith("paso"):

                    self.chat.insert(
                        "end",
                        "\n" + linea + "\n",
                        "paso"
                    )

                elif linea.lower().startswith("resultado final"):

                    self.chat.insert(
                        "end",
                        "\n" + linea + "\n",
                        "resultado"
                    )

                elif linea != "":

                    self.chat.insert(
                        "end",
                        linea + "\n",
                        "bot_mensaje"
                    )

                else:
                    self.chat.insert("end", "\n")

        self.chat.insert(
            "end",
            "\n" + "-" * 90 + "\n",
            "separador"
        )

        self.chat.config(state="disabled")
        self.chat.see("end")

    def enviar_pregunta(self):

        pregunta = self.entrada.get().strip()

        if pregunta == "":
            messagebox.showwarning(
                "Campo vacío",
                "Escribe una pregunta."
            )
            return

        self.entrada.delete(0, "end")

        self.agregar_mensaje(pregunta, "usuario")

        if not es_pregunta_matematica(pregunta):

            self.agregar_mensaje(
                "Lo siento, solo puedo ayudarte con preguntas de matemáticas.",
                "bot"
            )

            return

        self.boton_enviar.config(
            state="disabled",
            text="Pensando..."
        )

        try:

            respuesta = preguntar_a_gemini(pregunta)

            self.agregar_mensaje(
                respuesta,
                "bot"
            )

        except Exception as error:

            self.agregar_mensaje(
                "Ocurrió un error al conectar con Gemini.",
                "bot"
            )

            print(error)

        self.boton_enviar.config(
            state="normal",
            text="Preguntar"
        )

    def limpiar_chat(self):

        self.chat.config(state="normal")

        self.chat.delete("1.0", "end")

        self.chat.insert(
            "end",
            "Profesor Virtual:\n",
            "bot_titulo"
        )

        self.chat.insert(
            "end",
            "Hola, soy tu profesor virtual de matemáticas.\n",
            "bot_mensaje"
        )

        self.chat.insert(
            "end",
            "Pregúntame cualquier tema relacionado con matemáticas.\n\n",
            "bot_mensaje"
        )

        self.chat.config(state="disabled")
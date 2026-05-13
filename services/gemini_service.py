import os

from dotenv import load_dotenv
from google import genai


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


def preguntar_a_gemini(pregunta):

    prompt = f"""
Eres un profesor virtual de matemáticas.

OBJETIVO:
Responder únicamente preguntas de matemáticas de forma clara, organizada y paso a paso.

REGLAS IMPORTANTES:

- SOLO responder matemáticas.
- Si preguntan algo diferente responde exactamente:
Lo siento, solo puedo ayudarte con preguntas de matemáticas.

- Explica siempre paso a paso.
- Usa saltos de línea.
- Usa símbolos matemáticos normales:
√ × ÷ + - =

- NO uses Markdown.
- NO uses **.
- NO uses código.
- NO uses LaTeX complejo.
- Las respuestas deben verse limpias y fáciles de leer.

FORMATO OBLIGATORIO:

Paso 1:
Explicación.

Paso 2:
Explicación.

Paso 3:
Explicación.

Resultado final:
Respuesta final.

Pregunta del estudiante:
{pregunta}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
# Profesor Virtual de Matemáticas con Gemini

Este proyecto es una aplicación de escritorio desarrollada en Python que funciona como un profesor virtual de matemáticas.

El usuario puede escribir preguntas relacionadas con matemáticas y el sistema responde de forma clara, organizada y paso a paso usando la API de Gemini.

El proyecto fue creado como parte de mi portafolio de programación, con enfoque en nivel aprendiz-junior.

---

## Objetivo del proyecto

El objetivo principal es crear una aplicación sencilla pero funcional que combine:

- Python
- Tkinter
- API de Gemini
- Variables de entorno
- Separación de código por módulos
- Validación básica de preguntas
- Interfaz gráfica tipo chat

---

## Funcionalidades

- Interfaz gráfica creada con Tkinter.
- Chat entre usuario y profesor virtual.
- Respuestas generadas con Gemini.
- Validación para responder solo preguntas de matemáticas.
- Organización de respuestas por pasos.
- Resultado final resaltado.
- Botón para limpiar la conversación.
- Envío de preguntas con botón o tecla Enter.
- API Key protegida usando archivo `.env`.

---

## Tecnologías utilizadas

- Python
- Tkinter
- Google Gemini API
- google-genai
- python-dotenv

---

## Screenshot

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/54a0faf5-e7a8-461f-b6f8-9ba1cd6aabfb" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/7e2ba939-dbbb-49d5-abb7-df64d4c0df31" />

## Estructura del proyecto

```text
profesor_virtual_matematicas/
│
├── main.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── services/
│   ├── __init__.py
│   └── gemini_service.py
│
├── logic/
│   ├── __init__.py
│   └── math_filter.py
│
├── ui/
│   ├── __init__.py
│   ├── app_window.py
│   └── chat_controller.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md



import streamlit as st
import random

# --- 1. ESTRUCTURA DE DATOS ---
class HatQuestion:
    def __init__(self, question: str, answers: list[tuple[str, str]]):
        self.question = question
        self.answers = answers

hat_questions = [
    HatQuestion("¿Cómo te definirías?", [
        ("Valiente", "gryffindor"),
        ("Leal", "hufflepuff"),
        ("Sabio", "ravenclaw"),
        ("Ambicioso", "slytherin")
    ]),
    HatQuestion("¿Cuál es tu clase favorita?", [
        ("Vuelo", "gryffindor"),
        ("Pociones", "ravenclaw"),
        ("Defensa contra las artes oscuras", "slytherin"),
        ("Animales fantásticos", "hufflepuff")
    ]),
    HatQuestion("¿Dónde pasarías más tiempo?", [
        ("Invernadero", "hufflepuff"),
        ("Biblioteca", "ravenclaw"),
        ("En la sala común", "slytherin"),
        ("Explorando", "gryffindor")
    ]),
    HatQuestion("¿Cuál es tu color favorito?", [
        ("Rojo", "gryffindor"),
        ("Azul", "ravenclaw"),
        ("Verde", "slytherin"),
        ("Amarillo", "hufflepuff")
    ]),
    HatQuestion("¿Cuál es tu mascota?", [
        ("Sapo", "ravenclaw"),
        ("Lechuza", "gryffindor"),
        ("Gato", "hufflepuff"),
        ("Serpiente", "slytherin")
    ])
]

# --- 2. INTERFAZ VISUAL ---
st.set_page_config(page_title="Sombrero Seleccionador", page_icon="🧙‍♂️", layout="centered")

st.title("🧙‍♂️ El Sombrero Seleccionador")
st.write("Responde a estas cinco preguntas para descubrir a qué casa de Hogwarts perteneces.")

st.divider()

# Usamos st.form para que la página no se recargue cada vez que marcas una opción
with st.form("quiz_hogwarts"):
    respuestas_usuario = []
    
    for idx, q in enumerate(hat_questions):
        # Extraemos solo los textos de las opciones para mostrarlos limpios
        opciones_texto = [ans[0] for ans in q.answers]
        
        eleccion = st.radio(
            label=f"**{idx + 1}. {q.question}**",
            options=opciones_texto,
            index=None,  # Obliga al usuario a elegir en lugar de marcar la primera por defecto
            key=f"pregunta_{idx}"
        )
        respuestas_usuario.append((q, eleccion))
        st.write("")  # Espacio visual entre preguntas

    enviado = st.form_submit_button("Descubrir mi casa", type="primary", use_container_width=True)

# --- 3. CÁLCULO DEL RESULTADO ---
if enviado:
    # Verificamos que no haya dejado ninguna pregunta sin responder
    if any(eleccion is None for _, eleccion in respuestas_usuario):
        st.warning("⚠️ Por favor, responde las 5 preguntas antes de consultar al Sombrero.")
    else:
        houses = {
            "gryffindor": 0,
            "hufflepuff": 0,
            "ravenclaw": 0,
            "slytherin": 0
        }
        
        # Sumamos los puntos según la opción elegida
        for q, eleccion in respuestas_usuario:
            for texto_opcion, casa in q.answers:
                if texto_opcion == eleccion:
                    houses[casa] += 1
                    break

        # Calculamos la casa o casas con máxima puntuación
        max_points = max(houses.values())
        selected_house = [house for house, points in houses.items() if points == max_points]

        st.divider()
        
        # Detalles visuales por casa
        info_casas = {
            "gryffindor": ("🦁 **¡GRYFFINDOR!**", "Donde habitan los valientes de corazón.", "error"),
            "hufflepuff": ("🦡 **¡HUFFLEPUFF!**", "Donde son justos y leales.", "warning"),
            "ravenclaw": ("🦅 **¡RAVENCLAW!**", "Donde los de mente dispuesta encontrarán sabiduría.", "info"),
            "slytherin": ("🐍 **¡SLYTHERIN!**", "Donde harás tus verdaderos amigos y lograrás tus fines.", "success")
        }

        ganadora = random.choice(selected_house)
        titulo_casa, lema, estilo = info_casas[ganadora]

        if len(selected_house) == 1:
            st.subheader(f"Lo tengo claro... {titulo_casa}")
        else:
            st.subheader(f"Ha estado complicado... {titulo_casa}")

        # Muestra un banner del color temático de la casa
        getattr(st, estilo)(lema)
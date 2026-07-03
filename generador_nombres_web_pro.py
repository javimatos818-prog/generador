import random
import streamlit as st
import json
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="Generador Profesional de Nombres Españoles",
    page_icon="🇪🇸",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ====================== BASE DE DATOS AMPLIADA ======================
nombres_hombre = ["Antonio", "Manuel", "José", "Francisco", "David", "Juan", "Javier", "Daniel", "Carlos", "Miguel", "Alejandro", "Pablo", "Diego", "Luis", "Fernando", "Jorge", "Raúl", "Sergio", "Rafael", "Ángel", "Hugo", "Mateo", "Martín", "Lucas", "Leo", "Álvaro", "Adrián", "Gabriel", "Mario", "Enrique", "Alberto", "Pedro", "Andrés", "Vicente", "Ramón", "Jesús", "Tomás", "Emilio", "Joaquín", "Ricardo", "Roberto", "Santiago", "Eduardo", "Víctor", "Marcos", "Jaime", "Ignacio", "Óscar", "Rubén", "Nicolás", "Héctor", "Guillermo", "Cristian", "Felipe", "Esteban", "Gonzalo", "Samuel", "Iván", "Bruno"]

nombres_mujer = ["María", "Carmen", "Ana", "Laura", "Isabel", "Marta", "Lucía", "Sofía", "Paula", "Elena", "Julia", "Sara", "Emma", "Olivia", "Valeria", "Martina", "Alba", "Clara", "Daniela", "Andrea", "Cristina", "Patricia", "Raquel", "Natalia", "Irene", "Beatriz", "Rosa", "Dolores", "Pilar", "Mercedes", "Francisca", "Josefa", "Antonia", "Teresa", "Silvia", "Nuria", "Rocío", "Marina", "Eva", "Lidia", "Celia", "Gloria", "Inés", "Sandra", "Verónica", "Carolina", "Alicia", "Lorena", "Mónica", "Susana", "Catalina", "Victoria", "Camila", "Valentina", "Luna", "Aitana", "Vega", "Noa"]

apellidos = ["García", "Rodríguez", "González", "Fernández", "López", "Martínez", "Sánchez", "Pérez", "Gómez", "Martín", "Jiménez", "Hernández", "Ruiz", "Díaz", "Moreno", "Muñoz", "Álvarez", "Romero", "Gutiérrez", "Alonso", "Torres", "Navarro", "Domínguez", "Ramírez", "Ramos", "Vázquez", "Gil", "Serrano", "Morales", "Molina", "Blanco", "Delgado", "Ortega", "Ortiz", "Marín", "Rubio", "Medina", "Núñez", "Castillo", "Sanz", "Cortés", "Iglesias", "Suárez", "Castro", "Vega", "Cruz", "Flores", "Méndez", "Herrera", "Peña", "Reyes", "Fuentes", "Cabrera", "Vargas", "Campos", "Soto", "Vidal", "Santos", "Guerrero", "Rojas", "Vera", "Ferrer", "Pascual", "Aguilar", "Román", "Calvo", "Esteban", "Arroyo", "Ibáñez", "Soler"]

# ====================== HISTORIAL ======================
HISTORIAL_FILE = Path("historial_nombres.json")

def cargar_historial():
    if HISTORIAL_FILE.exists():
        try:
            with open(HISTORIAL_FILE, "r", encoding="utf-8") as f:
                return set(json.load(f))
        except:
            return set()
    return set()

def guardar_historial(historial):
    with open(HISTORIAL_FILE, "w", encoding="utf-8") as f:
        json.dump(list(historial), f, ensure_ascii=False)

# ====================== GENERADOR ======================
def generar_nombre(genero="aleatorio", historial=None):
    if historial is None:
        historial = cargar_historial()
    
    for _ in range(300):
        if genero.lower() == "hombre":
            nombre = random.choice(nombres_hombre)
            genero_str = "Hombre"
        elif genero.lower() == "mujer":
            nombre = random.choice(nombres_mujer)
            genero_str = "Mujer"
        else:
            if random.random() < 0.5:
                nombre = random.choice(nombres_hombre)
                genero_str = "Hombre"
            else:
                nombre = random.choice(nombres_mujer)
                genero_str = "Mujer"
        
        apellido1, apellido2 = random.sample(apellidos, 2)
        nombre_completo = f"{nombre} {apellido1} {apellido2}"
        
        if nombre_completo not in historial:
            historial.add(nombre_completo)
            guardar_historial(historial)
            return nombre_completo, genero_str
    return "Error de generación", "Error"

# ====================== INTERFAZ WEB PROFESIONAL ======================
st.title("🇪🇸 Generador Profesional de Nombres Españoles")
st.markdown("### Nombre + Dos Apellidos • Sistema Anti-repeticiones")

# Sidebar
with st.sidebar:
    st.header("Configuración")
    genero = st.radio("Género", ["Aleatorio", "Hombre", "Mujer"], horizontal=True)
    cantidad = st.slider("Cantidad de nombres", 1, 50, 10)
    
    st.markdown("---")
    st.caption(f"📊 Nombres únicos guardados: **{len(cargar_historial())}**")

# Botón principal
if st.button("🎲 Generar Nombres", type="primary", use_container_width=True):
    with st.spinner("Generando nombres..."):
        nuevos = []
        historial = cargar_historial()
        
        for _ in range(cantidad):
            nombre_completo, g = generar_nombre(genero.lower(), historial)
            if "Error" not in nombre_completo:
                nuevos.append(f"**{nombre_completo}** ({g})")
        
        # Mostrar resultados
        st.success(f"✅ ¡{len(nuevos)} nombres generados correctamente!")
        for n in nuevos:
            st.markdown(n)

# Historial
st.markdown("---")
col1, col2 = st.columns([3,1])
with col1:
    st.subheader("📋 Historial de Nombres Generados")
with col2:
    if st.button("🗑️ Limpiar Todo"):
        if HISTORIAL_FILE.exists():
            HISTORIAL_FILE.unlink()
        st.success("Historial borrado")
        st.rerun()

historial = sorted(list(cargar_historial()))
if historial:
    for nombre in historial[-15:]:  # últimos 15
        st.text(nombre)
else:
    st.info("Aún no hay nombres generados.")

st.caption("Los nombres se guardan automáticamente • Nunca se repiten")
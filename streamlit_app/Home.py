import streamlit as st
from utils.navbar import create_navbar
from utils.styling import add_bg_from_local

st.set_page_config(
    page_title="Orientation Clinique MedAI",
    page_icon=":material/stethoscope:",
    layout="wide",
)

add_bg_from_local("assets/hero.png")

create_navbar("Accueil")

st.title("Orientation Clinique MedAI", text_alignment="center")



with st.container(border=True):
    st.markdown("### :material/medical_services: Bienvenue dans le Workflow Clinique Simulé MedAI")
    st.write("Ceci est un projet académique simulant un flux de travail clinique orchestré par plusieurs agents. Il intègre LangGraph, LangChain et des outils MCP pour guider l'admission du patient et générer des synthèses d'orientation structurées pour l'examen par le médecin.")

st.write("")

st.markdown("### :material/timeline: Étapes du workflow")

col1, col2, col3 = st.columns(3)
with col1.container(border=True):
    st.markdown("#### :material/assignment: 1. Cas Initial")
    st.caption("Recueil des données démographiques et symptômes initiaux.")

with col2.container(border=True):
    st.markdown("#### :material/forum: 2. Agent IA")
    st.caption("Chat interactif pour affiner le tableau clinique.")

with col3.container(border=True):
    st.markdown("#### :material/summarize: 3. Synthèse")
    st.caption("Synthèse par l'IA et évaluation des risques.")

col4, col5 = st.columns(2)
with col4.container(border=True):
    st.markdown("#### :material/stethoscope: 4. Médecin")
    st.caption("Tableau de bord pour la validation humaine.")

with col5.container(border=True):
    st.markdown("#### :material/description: 5. Rapport")
    st.caption("Rapport clinique finalisé et exportable.")

st.write("")
st.info("👇 **Cliquez ci-dessous** pour commencer une nouvelle consultation.", icon=":material/arrow_downward:")
with st.container(horizontal_alignment="center"):
    if st.button("Commencer la consultation", type="primary", use_container_width=True):
        st.switch_page("pages/01_Initial_Case.py")

# Initialize session state variables if they don't exist
if 'thread_id' not in st.session_state:
    st.session_state.thread_id = None
if 'patient_data' not in st.session_state:
    st.session_state.patient_data = {}
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []
if 'summary' not in st.session_state:
    st.session_state.summary = None

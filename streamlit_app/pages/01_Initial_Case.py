import streamlit as st
import time
from utils.api import start_session
from utils.navbar import create_navbar

st.set_page_config(page_title="Cas Initial", page_icon=":material/person_add:")

create_navbar("Cas Initial")

st.header(" Cas Patient Initial")
st.write("Veuillez saisir les informations préliminaires du patient pour démarrer le flux de travail.")

with st.form("patient_form"):
    name = st.text_input("Nom du patient", placeholder="Votre nom et prenom")
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Âge", min_value=0, max_value=120, value=30)
    with col2:
        gender = st.selectbox("Genre", ["Femme", "Homme", "Autre"])
    
    symptoms = st.text_area("Symptômes Principaux", placeholder="Décrivez les symptômes en détail...", height=150)
    duration = st.text_input("Durée des symptômes", placeholder="ex: 3 jours, 2 semaines")
    
    submitted = st.form_submit_button("Démarrer la consultation", type="primary")

    if submitted:
        if not name or not symptoms:
            st.error("Le nom et les symptômes sont obligatoires !")
        else:
            with st.spinner("Initialisation de la session en cours..."):
                patient_data = {
                    "name": name,
                    "age": age,
                    "gender": gender,
                    "symptoms": symptoms,
                    "duration": duration
                }
                res = start_session(patient_data)
                st.session_state.thread_id = res['thread_id']
                st.session_state.patient_data = patient_data
                st.session_state.chat_messages = [] # Reset chat
                st.session_state.summary = None # Reset summary
                if 'q_count' in st.session_state:
                    del st.session_state['q_count']
                st.switch_page("pages/02_Diagnostic_Agent.py")

if st.session_state.get('thread_id'):
    st.write("---")
    st.info("Une consultation est déjà en cours.", icon=":material/info:")
    if st.button("Continuer vers l'Agent IA", type="secondary"):
        st.switch_page("pages/02_Diagnostic_Agent.py")

import streamlit as st
from utils.navbar import create_navbar

st.set_page_config(page_title="Rapport Final", page_icon=":material/description:", layout="wide")

create_navbar("Rapport")

st.title("Rapport Médical Final", anchor=False)

if 'thread_id' not in st.session_state or not st.session_state.thread_id:
    st.warning("Aucune session active.", icon=":material/warning:")
    st.stop()
    
if 'physician_instructions' not in st.session_state:
    st.warning("Veuillez terminer la révision du médecin avant de générer le rapport.", icon=":material/warning:")
    st.stop()

st.success("Rapport généré avec succès !", icon=":material/check_circle:")
st.write(f"**ID de Session :** `{st.session_state.thread_id}`")

st.space()

col1, col2, col3, col4 = st.columns(4)
pd = st.session_state.patient_data
col1.metric("Nom du Patient", pd.get('name', 'N/A'))
col2.metric("Âge", pd.get('age', 'N/A'))
col3.metric("Genre", pd.get('gender', 'N/A'))
col4.metric("Durée", pd.get('duration', 'N/A'))

st.subheader("Synthèse Clinique", anchor=False)
st.write(st.session_state.summary.get('symptoms_summary', 'N/A'))

st.subheader("Risque & Orientation", anchor=False)
risk = st.session_state.summary.get('risk_level', 'N/A')
risk_fr = "Modéré" if risk == "Moderate" else "Faible" if risk == "Low" else "Élevé" if risk == "High" else risk
color = "orange" if risk == "Moderate" else "green" if risk == "Low" else "red"
st.markdown(f"*{st.session_state.summary.get('interim_recommendation', 'N/A')}*  (Risque : :{color}-badge[{risk_fr}])")

st.subheader("Instructions Validées par le Médecin", anchor=False)
with st.container(border=True):
    st.write(st.session_state.physician_instructions)

st.space()

if st.button("Terminer la consultation et recommencer", type="primary"):
    st.session_state.clear()
    st.switch_page("Home.py")

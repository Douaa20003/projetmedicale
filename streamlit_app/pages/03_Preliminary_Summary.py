import streamlit as st
from utils.api import get_consultation_summary
from utils.navbar import create_navbar

st.set_page_config(page_title="Synthèse Préliminaire", page_icon=":material/summarize:")

create_navbar("Synthèse")

st.header(" Synthèse Préliminaire")

if 'thread_id' not in st.session_state or not st.session_state.thread_id:
    st.warning("Aucune session active trouvée. Veuillez commencer par le 'Cas Initial'.", icon=":material/warning:")
    st.stop()

if 'q_count' not in st.session_state or st.session_state.q_count <= st.session_state.total_q:
    st.warning("Veuillez d'abord terminer le questionnaire de l'Agent Diagnostique.", icon=":material/warning:")
    st.stop()

if st.session_state.summary is None:
    with st.spinner("Génération de la synthèse d'orientation en cours..."):
        res = get_consultation_summary(st.session_state.thread_id, st.session_state.chat_messages, st.session_state.patient_data)
        st.session_state.summary = res
else:
    res = st.session_state.summary

st.markdown("### Contexte Généré par l'IA")


risk = res.get("risk_level", "Unknown")
risk_fr = "Modéré" if risk == "Moderate" else "Faible" if risk == "Low" else "Élevé" if risk == "High" else risk
color = "orange" if risk == "Moderate" else "green" if risk == "Low" else "red"
st.markdown(f"**Niveau de Risque :** :{color}-badge[{risk_fr}]")

st.space()

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("Résumé des Symptômes", anchor=False)
        st.write(res.get("symptoms_summary", ""))

with col2:
    with st.container(border=True):
        st.subheader("Recommandation Provisoire", anchor=False)
        st.info(res.get("interim_recommendation", ""), icon=":material/lightbulb:")

st.success("Synthèse générée. Vous pouvez maintenant passer à l'étape suivante.", icon=":material/check_circle:")

st.write("---")
if st.button("Suivant", type="primary"):
    st.switch_page("pages/04_Physician_Review.py")

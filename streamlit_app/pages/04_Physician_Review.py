import streamlit as st
from utils.navbar import create_navbar

st.set_page_config(page_title="Révision Médecin", page_icon=":material/medical_services:", layout="wide")

create_navbar("Révision")

st.header("Tableau de Bord de Révision Médicale")

if 'thread_id' not in st.session_state or not st.session_state.thread_id:
    st.warning("Aucune session active trouvée.", icon=":material/warning:")
    st.stop()

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Informations du Patient", anchor=False)
    with st.container(border=True):
        pd = st.session_state.patient_data
        st.write(f"**Nom :** {pd.get('name', 'N/A')}")
        st.write(f"**Âge :** {pd.get('age', 'N/A')}")
        st.write(f"**Genre :** {pd.get('gender', 'N/A')}")
        st.write(f"**Durée :** {pd.get('duration', 'N/A')}")
        st.write(f"**Symptômes Initiaux :** {pd.get('symptoms', 'N/A')}")

with col2:
    st.subheader("Synthèses IA", anchor=False)
    safesum = st.session_state.summary or {}
    st.info(f"**Symptômes :** {safesum.get('symptoms_summary', 'Non généré pour le moment.')}", icon=":material/info:")
    st.warning(f"**Recommandation :** {safesum.get('interim_recommendation', 'Non généré pour le moment.')}", icon=":material/warning:")

    st.space()

    st.subheader("Instructions & Validation du Médecin", anchor=False)
    instructions = st.text_area("Saisissez ici le plan de traitement final, les ajustements ou le protocole de prescription :", height=150)
    
    if st.button("Valider et Générer le Rapport", type="primary"):
        if not instructions:
            st.error("Veuillez ajouter des instructions ou des notes de validation.", icon=":material/error:")
        else:
            st.session_state.physician_instructions = instructions
            st.switch_page("pages/05_Final_Report.py")

if st.session_state.get('physician_instructions'):
    st.write("---")
    st.info("Validation du médecin déjà enregistrée.", icon=":material/info:")
    if st.button("Voir le Rapport Final", type="secondary"):
        st.switch_page("pages/05_Final_Report.py")

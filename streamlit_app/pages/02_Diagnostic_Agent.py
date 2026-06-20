import streamlit as st
from utils.api import start_consultation, resume_consultation
from utils.navbar import create_navbar

st.set_page_config(page_title="Agent Diagnostique", page_icon=":material/support_agent:")

create_navbar("Diagnostic")

st.header(" Agent Diagnostique")

if 'thread_id' not in st.session_state or not st.session_state.thread_id:
    st.warning("Aucune session active trouvée. Veuillez commencer par le 'Cas Initial'.", icon=":material/warning:")
    st.stop()

# Initialize variables if returning to page
if 'q_count' not in st.session_state:
    st.session_state.q_count = 0
    st.session_state.total_q = 5

st.caption(f"Question {min(st.session_state.q_count, st.session_state.total_q)} sur {st.session_state.total_q}")

# Display chat history
for message in st.session_state.chat_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Start consultation if no messages yet
if len(st.session_state.chat_messages) == 0:
    with st.spinner("L'agent analyse votre cas..."):
        res = start_consultation(st.session_state.thread_id, st.session_state.patient_data)
        st.session_state.chat_messages.append({"role": "assistant", "content": res["question"]})
        st.session_state.q_count = res["question_count"]
        st.session_state.total_q = res["total_questions"]
        st.rerun()

# Accept user input
if st.session_state.q_count <= st.session_state.total_q:
    if prompt := st.chat_input("Tapez votre réponse..."):
        # Display user message
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Get bot response
        if st.session_state.q_count < st.session_state.total_q:
            with st.chat_message("assistant"):
                with st.spinner("L'agent est en train d'écrire..."):
                    res = resume_consultation(st.session_state.thread_id, prompt, st.session_state.q_count, st.session_state.chat_messages, st.session_state.patient_data)
                    st.markdown(res["question"])
                    st.session_state.chat_messages.append({"role": "assistant", "content": res["question"]})
                    st.session_state.q_count = res["question_count"]
        else:
            st.session_state.q_count += 1
            with st.chat_message("assistant"):
                st.success("Analyse terminée ! Veuillez passer à la 'Synthèse'.", icon=":material/check_circle:")
            st.session_state.chat_messages.append({"role": "assistant", "content": "Analyse terminée ! Veuillez passer à la 'Synthèse'."})
else:
    st.info("La séquence de consultation est terminée. Veuillez passer à l'étape suivante.", icon=":material/info:")

if st.session_state.get('q_count', 0) > st.session_state.get('total_q', 5):
    st.write("---")
    if st.button("Suivant", type="primary"):
        st.switch_page("pages/03_Preliminary_Summary.py")

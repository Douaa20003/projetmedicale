import os
import uuid
import json
import re
from google import genai
import streamlit as st

def get_client():
    api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY"))
    if not api_key:
        api_key = st.session_state.get("gemini_api_key_input")
        
    if not api_key:
        st.error("⚠️ Clé d'API manquante ! Renseignez la clé `GEMINI_API_KEY` dans vos `.streamlit/secrets.toml`, ou en variable d'environnement système.", icon="🚨")
        key = st.text_input("Saisissez temporairement votre clé API Google Gemini :", type="password", key="gemini_api_key_input")
        if key:
            st.rerun()
        st.stop()
    return genai.Client(api_key=api_key)

def start_session(patient_data):
    thread_id = 'th_' + str(uuid.uuid4())[:8]
    return {"thread_id": thread_id}

def start_consultation(thread_id, patient_data):
    client = get_client()
    prompt = f"""
Tu es un assistant médical de pré-diagnostic.
Voici les informations du patient :
- Nom : {patient_data.get('name')}
- Âge : {patient_data.get('age')}
- Sexe : {patient_data.get('gender')}
- Date d'apparition des symptômes : {patient_data.get('duration')}
- Symptômes décrits : {patient_data.get('symptoms')}

Pose la toute PREMIÈRE question pertinente pour mieux comprendre l'état de ce patient, de manière empathique.
Ne pose qu'UNE SEULE question. Sois concis.
"""
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    return {
        "question": response.text.strip(),
        "question_count": 1,
        "total_questions": 5
    }

def resume_consultation(thread_id, user_message, current_count, chat_history, patient_data):
    client = get_client()
    
    context = ""
    for msg in chat_history:
        role = "Médecin" if msg["role"] == "assistant" else "Patient"
        context += f"{role}: {msg['content']}\n"
    
    prompt = f"""
Tu es un assistant médical pour un pré-diagnostic.
Informations patient : Âge {patient_data.get('age')}, M/F: {patient_data.get('gender')}, Motif: {patient_data.get('symptoms')}.

Historique de votre conversation :
{context}

Le patient vient de répondre : "{user_message}"

Pose une SEULE question pertinente de suivi. Reste concis et empathique. Ne pose pas de question déjà posée. L'objectif est d'éliminer les cas graves.
"""
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    return {
        "question": response.text.strip(),
        "question_count": current_count + 1,
        "total_questions": 5
    }

def get_consultation_summary(thread_id, chat_history, patient_data):
    client = get_client()
    
    context = ""
    for msg in chat_history:
        role = "Médecin" if msg["role"] == "assistant" else "Patient"
        context += f"{role}: {msg['content']}\n"

    prompt = f"""
Tu es un expert médical humain. Rédige une synthèse basée sur le pré-entretien suivant :
Motif initial : {patient_data.get('symptoms')}
Détails discutés :
{context}

Format attendu JSON (renvoie uniquement le JSON valide, sans bloc de code markdown, avec les 3 clés exactes):
{{
  "symptoms_summary": "Résumé clinique concis",
  "interim_recommendation": "Recommandation globale à destination du médecin",
  "risk_level": "Faible, Modéré ou Élevé"
}}
"""
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    
    text = response.text.strip()
    text = re.sub(r"```json\s*", "", text)
    text = re.sub(r"```\s*", "", text)
    
    try:
        data = json.loads(text)
    except:
        data = {
            "symptoms_summary": "Erreur d'analyse de la réponse brute. Consultez les logs.",
            "interim_recommendation": "L'API a répondu dans un format instable.",
            "risk_level": "Inconnu"
        }
    return data

def get_final_report(thread_id, physician_instructions):
    return {
        "status": "Success",
        "report_url": f"/docs/report_{thread_id}.pdf"
    }

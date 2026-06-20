import streamlit as st

def create_navbar(active_page):
    st.markdown("""
        <style>
        .block-container {
            padding-top: 2rem !important;
        }
        .stButton > button {
            width: 100%;
        }
        [data-testid="stSidebarNav"] {
            display: none !important;
        }
        </style>
    """, unsafe_allow_html=True)

    pages = [
        {"name": "Accueil", "path": "Home.py"},
        {"name": "Cas Initial", "path": "pages/01_Initial_Case.py"},
        {"name": "Diagnostic", "path": "pages/02_Diagnostic_Agent.py"},
        {"name": "Synthèse", "path": "pages/03_Preliminary_Summary.py"},
        {"name": "Révision", "path": "pages/04_Physician_Review.py"},
        {"name": "Rapport", "path": "pages/05_Final_Report.py"}
    ]
    
    st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
    cols = st.columns(len(pages))
    
    for i, page in enumerate(pages):
        with cols[i]:
            button_type = "primary" if page["name"] == active_page else "secondary"
            if st.button(page["name"], type=button_type, key=f"nav_{page['name']}"):
                st.switch_page(page["path"])

import base64
import streamlit as st

def add_bg_from_local(image_file):
    """
    Injects a local image as the background of the Streamlit application using CSS and base64.
    Also adds a slight blur/translucency back to containers to ensure text remains readable.
    """
    with open(image_file, "rb") as image_file_obj:
        encoded_string = base64.b64encode(image_file_obj.read()).decode()
    
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: linear-gradient(rgba(255, 255, 255, 0.85), rgba(255, 255, 255, 0.85)), url(data:image/{"png"};base64,{encoded_string});
            background-size: cover;
            background-repeat: no-repeat;
            background-position: center;
            background-attachment: fixed;
        }}
        
        /* Add slight translucency to bordered containers for better text readability */
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(4px);
            border-radius: 8px;
        }}
        
        /* Enhance text contrast */
        h1, h2, h3, h4 {{
            font-weight: 600 !important;
            text-shadow: 0px 1px 2px rgba(255,255,255,0.8);
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

import streamlit as st
from utils.auth import update_credentials
from utils.translation import set_language, gettext

def show(lang):
    st.title(gettext("System Settings"))
    
    # Language Settings
    st.subheader(gettext("Language Preferences"))
    current_lang = st.session_state.language
    new_lang = st.radio(
        gettext("Select Language"), 
        ["English", "Swahili"],
        index=0 if current_lang == "English" else 1
    )
    
    if new_lang != current_lang:
        st.session_state.language = new_lang
        st.rerun()
    
    # User Management
    st.subheader(gettext("Admin Credentials"))
    with st.form("auth_update"):
        username = st.text_input(gettext("New Username"))
        password = st.text_input(gettext("New Password"), type="password")
        
        if st.form_submit_button(gettext("Update Credentials")):
            if update_credentials(username, password):
                st.success(gettext("Credentials updated successfully"))
    
    # System Info
    st.subheader(gettext("About This System"))
    st.markdown(f"""
    **{gettext("Jiinue Microfinance Suite")}**  
    {gettext("Version")}: 2.1.0  
    {gettext("Designed for")}: Kenyan MFIs  
    {gettext("Regulatory Compliance")}: CBK Guidelines 2023
    """)
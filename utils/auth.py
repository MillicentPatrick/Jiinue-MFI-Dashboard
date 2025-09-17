import streamlit as st
from dotenv import load_dotenv
import os
import sys

def configure_auth():
    """Load authentication credentials from .env file"""
    try:
        load_dotenv()
        st.session_state.setdefault('demo_username', os.getenv('DEMO_USER', 'admin'))
        st.session_state.setdefault('demo_password', os.getenv('DEMO_PASS', 'jiinue123'))
    except Exception as e:
        st.error(f"Failed to load authentication configuration: {str(e)}")
        sys.exit(1)

def authenticate():
    """Kenyan microfinance authentication system with proper session management"""
    if not hasattr(st.session_state, 'auth_initialized'):
        configure_auth()
        st.session_state.auth_initialized = True
        st.session_state.authenticated = False
    
    if not st.session_state.authenticated:
        st.title("Jiinue Microfinance Login")
        login_form = st.empty()
        
        with login_form.form("login_form"):
            username = st.text_input("Username", help="Use admin/jiinue123 for demo")
            password = st.text_input("Password", type="password")
            submit_button = st.form_submit_button("Login")
            
            if submit_button:
                try:
                    if (username == st.session_state.demo_username and 
                        password == st.session_state.demo_password):
                        st.session_state.authenticated = True
                        login_form.empty()  # Clear the form
                        st.rerun()
                    else:
                        st.error("Invalid credentials for Kenyan MFI system")
                except Exception as e:
                    st.error(f"Authentication error: {str(e)}")
        
        # Prevent the rest of the app from running
        st.stop()

def update_credentials(new_username, new_password):
    """Update demo credentials with Kenyan validation"""
    try:
        if not new_password or len(new_password) < 8:
            raise ValueError("Password must be at least 8 characters (CBK security guidelines)")
        
        if new_username:
            if len(new_username) < 4:
                raise ValueError("Username must be at least 4 characters")
            st.session_state.demo_username = new_username
            
        if new_password:
            st.session_state.demo_password = new_password
            
        return True
    except ValueError as e:
        st.error(str(e))
        return False
    except Exception as e:
        st.error(f"Failed to update credentials: {str(e)}")
        return False
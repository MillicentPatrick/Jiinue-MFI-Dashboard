import streamlit as st
import base64
import os
from utils.credit_scoring import get_crb_tier

def show(data, lang):
    st.title(lang["crb_title"])
    
    # Client selector
    client_id = st.selectbox(
        lang["select_client"],
        options=data["credit"]["ClientID"]
    )
    client = data["credit"][data["credit"]["ClientID"] == client_id].iloc[0]

    # Simulated CRB API call
    crb_data = {
        "score": 678,
        "blacklisted": False,
        "institution": "Metropol CRB",
        "last_updated": "2023-11-15"
    }
    
    # Display
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(lang["crb_score"], crb_data["score"])
    with col2:
        tier = get_crb_tier(crb_data["score"])
        st.metric(lang["crb_tier"], tier)
    with col3:
        st.metric(lang["last_updated"], crb_data["last_updated"])
    
    # Visual
    st.progress((crb_data["score"] - 300) / 600)
    
    # Regulatory info
    with st.expander(lang["crb_regulations"]):
        st.markdown(f"""
        ### {lang["key_regulations"]}
        - **{lang["reporting_threshold"]}**: Ksh 1,000
        - **{lang["blacklist_duration"]}**: 5 years
        - **{lang["dispute_period"]}**: 21 days
        """)
        
        # PDF Viewer - FIXED: Read the file once and reuse the content
        st.markdown("### Official CBK Guidelines")
        
        pdf_path = "assets/cbk_guidelines.pdf"
        
        # Check if file exists first
        if not os.path.exists(pdf_path):
            st.error(f"PDF file not found: {pdf_path}")
            st.info("Please ensure the file exists in the assets folder")
            return
        
        try:
            # Read the file content once
            with open(pdf_path, "rb") as f:
                pdf_bytes = f.read()
            
            # Create base64 encoded version for embedding
            base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
            
            # Display PDF
            pdf_display = f'<embed src="data:application/pdf;base64,{base64_pdf}" width="700" height="500" type="application/pdf">'
            st.markdown(pdf_display, unsafe_allow_html=True)
            
            # Download Button - use the same bytes
            st.download_button(
                label=lang["download_guide"],
                data=pdf_bytes,
                file_name="CBK_Microfinance_Guidelines.pdf",
                mime="application/pdf"
            )
            
        except Exception as e:
            st.error(f"Error loading PDF file: {e}")
            st.info("Please check if the file is a valid PDF and not corrupted")
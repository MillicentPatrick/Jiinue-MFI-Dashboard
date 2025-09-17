import streamlit as st
from utils.auth import authenticate
from utils.translation import set_language
from utils.data_loader import load_all_data

# Configuration
st.set_page_config(
    page_title="Jiinue Microfinance",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    # Authentication
    authenticate()
    
    # Language Setting (English/Swahili)
    lang = set_language()
    
    # Load data with caching
    data = load_all_data()
    
    # Debug: Show what data was loaded
    if st.sidebar.checkbox("Debug Data"):
        st.sidebar.write("Data keys:", list(data.keys()))
        for key, df in data.items():
            st.sidebar.write(f"{key}: {len(df)} rows")
    
    # Navigation
    st.sidebar.image("assets/logo.png", width=120)
    st.sidebar.title(lang["navigation"])
    page = st.sidebar.radio("", [
        lang["pages"]["dashboard"],
        lang["pages"]["transactions"],
        lang["pages"]["crb"],
        lang["pages"]["settings"]
    ])
    
    # Page routing
    if page == lang["pages"]["dashboard"]:
        from pages import dashboard
        dashboard.show(data, lang)
    elif page == lang["pages"]["transactions"]:
        from pages import transactions
        transactions.show(data, lang)
    elif page == lang["pages"]["crb"]:
        from pages import crb_check
        crb_check.show(data, lang)
    else:
        from pages import settings
        settings.show(lang)

if __name__ == "__main__":
    main()
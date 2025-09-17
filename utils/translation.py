import streamlit as st

# Translation dictionaries
SWAHILI = {
    "navigation": "Urambazaji",
    "pages": {
        "dashboard": "Dashibodi",
        "transactions": "Shughuli",
        "crb": "Angalia CRB",
        "settings": "Mipangilio"
    },
    "crb_title": "Taarifa za CRB",
    "select_client": "Chagua Mteja",
    "crb_score": "Alama ya CRB",
    "crb_tier": "Daraja",
    "last_updated": "Imesasishwa",
    "crb_regulations": "Kanuni za CRB za Kenya",
    "key_regulations": "Kanuni Muhimu",
    "reporting_threshold": "Kizingiti cha Kuripoti",
    "blacklist_duration": "Muda wa Njia Nyeusi",
    "dispute_period": "Muda wa Kudai",
    "download_guide": "Pakua Mwongozo wa CBK",
    "crb_rule1": "Muda wa kusafisha: Miaka 5 kwa madeni yaliyolipwa kikamilifu",
    "crb_rule2": "Kizingiti cha chini: Ksh 1,000 kwa kuorodhesha",
    "crb_rule3": "Mchakato wa mgogoro: Siku 21 kwa uamuzi kupitia CRB Kenya",
    "download_guidelines": "Pakua Mwongozo wa CBK"
}

ENGLISH = {
    "navigation": "Navigation",
    "pages": {
        "dashboard": "Dashboard",
        "transactions": "Transactions",
        "crb": "CRB Check",
        "settings": "Settings"
    },
    "crb_title": "CRB Information",
    "select_client": "Select Client",
    "crb_score": "CRB Score",
    "crb_tier": "Tier",
    "last_updated": "Last Updated",
    "crb_regulations": "Kenyan CRB Regulations",
    "key_regulations": "Key Regulations",
    "reporting_threshold": "Reporting Threshold",
    "blacklist_duration": "Blacklist Duration",
    "dispute_period": "Dispute Period",
    "download_guide": "Download CBK Guide",
    "crb_rule1": "Clearing period: 5 years for fully settled debts",
    "crb_rule2": "Minimum threshold: Ksh 1,000 for listing",
    "crb_rule3": "Dispute process: 21 days for resolution via CRB Kenya",
    "download_guidelines": "Download CBK Guidelines"
}

def set_language():
    """Set and return current language"""
    if 'language' not in st.session_state:
        st.session_state.language = "English"
    
    lang = st.sidebar.radio("Language", ["English", "Swahili"], horizontal=True)
    if lang != st.session_state.language:
        st.session_state.language = lang
        st.rerun()
    
    return SWAHILI if st.session_state.language == "Swahili" else ENGLISH

def gettext(text):
    """Get translation for current language"""
    if 'language' not in st.session_state:
        st.session_state.language = "English"
    
    translations = SWAHILI if st.session_state.language == "Swahili" else ENGLISH
    return translations.get(text, text)

def get_current_language():
    """Get current language code"""
    return st.session_state.get('language', 'English')
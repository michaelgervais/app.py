import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Configuration Google Sheets
@st.cache_resource
def connect_sheets():
    scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
    creds = Credentials.from_service_account_info(
        st.secrets["gcp_service_account"], scopes=scope)
    client = gspread.authorize(creds)
    return client

# Connexion au Google Sheet
client = connect_sheets()
sheet = client.open_by_key(st.secrets["google_sheet_id"])  # Utilise l'ID depuis les secrets

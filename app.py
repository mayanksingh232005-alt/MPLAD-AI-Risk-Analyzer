import os
import joblib
import streamlit as st
import pandas as pd

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MPLAD AI Risk Analyzer",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PROFESSIONAL UI THEME
# ============================================================

st.markdown(
    """
    <style>
    :root {
        --navy: #10243A;
        --blue: #1D4ED8;
        --teal: #0F766E;
        --ink: #172B4D;
        --muted: #64748B;
        --line: #DCE5EF;
        --surface: #F5F8FC;
    }
    .stApp {
        background: linear-gradient(180deg, #F7FAFE 0%, #FFFFFF 48%, #F7FAFE 100%);
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: rgba(247,250,254,0.88); }
    [data-testid="stSidebar"] {
        background: #10243A;
        border-right: 1px solid #203B58;
    }

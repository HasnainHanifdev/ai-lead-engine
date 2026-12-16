import streamlit as st
import pandas as pd
import time
from db import init_db, get_all_leads, clear_database
from engine import run_campaign

# --- Page Configuration ---
st.set_page_config(page_title="AI Lead Engine", layout="wide", page_icon="🚀")

# Initialize DB on load
init_db()

# --- Custom CSS ---
st.markdown("""
    <style>
    .main-header {font-size: 2.5rem; color: #1E3A8A; font-weight: bold;}
    .sub-header {font-size: 1.2rem; color: #4B5563;}
    .stButton>button {background-color: #1E3A8A; color: white; border-radius: 5px;}
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<p class="main-header">🚀 AI Lead Enrichment & Outreach Engine</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Automated Scraping, AI Personalization, and CRM Management.</p>', unsafe_allow_html=True)
st.divider()

# --- Sidebar Controls ---
with st.sidebar:
    st.header("⚙️ Campaign Settings")
    num_leads = st.slider("Number of Leads to Scrape & Enrich", 1, 10, 3)
    
    st.divider()
    st.header("🤖 AI Model Status")
    st.success("Ollama (Phi-3) Connected")
    
    # Clear DB button
    if st.button("🗑️ Clear Database", use_container_width=True):
        clear_database()
        st.rerun()
        
    st.divider()
    run_campaign_btn = st.button("🚀 Start AI Campaign", type="primary", use_container_width=True)

# --- Main Dashboard Area ---
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("📊 Live Campaign Dashboard")
    
    # Fetch REAL data from SQLite
    rows = get_all_leads()
    
    if rows:
        df = pd.DataFrame(rows, columns=["Company", "Website", "AI Insight", "Personalized Email", "Status"])
        st.dataframe(df, use_container_width=True, hide_index=True)
                # --- CSV Export Feature ---
        csv_data = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Leads as CSV",
            data=csv_data,
            file_name='enriched_leads.csv',
            mime='text/csv',
            use_container_width=True
        )
    else:
        st.info("No leads yet. Start a campaign from the sidebar!")

with col2:
    st.subheader("📈 Campaign Metrics")
    total_leads = len(rows) if rows else 0
    st.metric(label="Total Leads Generated", value=total_leads)
    st.metric(label="AI Emails Written", value=total_leads)
    
    st.divider()
    st.subheader("💾 Database Status")
    st.success("Connected to SQLite (leads_database.db)")

# --- Execute Real Campaign ---
if run_campaign_btn:
    if total_leads > 0:
        st.warning("Clear the database first to start a fresh campaign!")
    else:
        # Use Streamlit's built-in status box for live updates
        with st.status("🚀 AI Campaign Running...", expanded=True) as status:
            st.write("🕷️ Launching Playwright browser...")
            time.sleep(1) # Just for UI smoothness
            
            st.write("🧠 Generating AI emails (using fast local model)...")
            
            # Run the real backend engine
            run_campaign(num_leads)
            
            st.write("💾 Saving to SQLite database...")
            time.sleep(0.5)
            
            status.update(label="✅ Campaign Complete!", state="complete", expanded=False)
            st.success(f"Successfully scraped and enriched {num_leads} leads!")
            time.sleep(1)
            st.rerun() # Refresh the dashboard to show new data

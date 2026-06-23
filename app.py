import streamlit as st
import pandas as pd

# Page setup for a premium, clean look
st.set_page_config(page_title="EuroFreight RoRo Routing Engine", page_icon="🚢", layout="wide")

st.title("🚢 EuroFreight Global RoRo Routing Engine")
st.markdown("### Internal Logistics & Pure RoRo/PCTC Directory")
st.markdown("---")

# Comprehensive RoRo-only database matrix
@st.cache_data
def load_roro_data():
    return pd.DataFrame([
        # Koper Core Routes
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Linea Messina", "Service Type": "Weekly Liner", "Transit Time": "7–9 Days", "Local Port Agent": "Neptune International", "Booking Desk": "gen-mgt@neptune-si.eu | +386 31 639 661"},
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Höegh Autoliners", "Service Type": "Deep-Sea PCTC", "Transit Time": "10–12 Days", "Local Port Agent": "Centralog Koper", "Booking Desk": "mg.sikop@centralog.com | +386 5 61 06 000"},
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Jeddah (Saudi Arabia)", "Vessel Operator": "Linea Messina", "Service Type": "Bi-Weekly Liner", "Transit Time": "9–11 Days", "Local Port Agent": "Neptune International", "Booking Desk": "gen-mgt@neptune-si.eu"},
        
        # Antwerp-Bruges Core Routes
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Grimaldi Lines", "Service Type": "Fixed RoRo Schedule", "Transit Time": "12–14 Days", "Local Port Agent": "Grimaldi Belgium", "Booking Desk": "info@grimaldi.be | +32 3 545 94 11"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Jeddah (Saudi Arabia)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Regular PCTC Loop", "Transit Time": "14–16 Days", "Local Port Agent": "Höegh Antwerp", "Booking Desk": "antwerp@hoegh.com"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Alexandria (Egypt)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Regular RoRo", "Transit Time": "10–12 Days", "Local Port Agent": "WW Ocean Belgium", "Booking Desk": "belgium.bookings@2wglobal.com"},
        
        # Bremerhaven Core Routes
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Monthly RoRo Loop", "Transit Time": "15–17 Days", "Local Port Agent": "WW Ocean Germany", "Booking Desk": "germany.bookings@2wglobal.com"},
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Jeddah (Saudi Arabia)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Regular PCTC Loop", "Transit Time": "16–18 Days", "Local Port Agent": "Höegh Bremen", "Booking Desk": "bremen@hoegh.com"},
        
        # Genoa Core Routes
        {"Origin Port": "Genoa (Italy)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Linea Messina", "Service Type": "Direct Weekly Liner", "Transit Time": "5–6 Days", "Local Port Agent": "Messina Group HQ", "Booking Desk": "info@messinaline.it | +39 010 53961"},
        {"Origin Port": "Genoa (Italy)", "Destination Port": "Port Said (Egypt)", "Vessel Operator": "Grimaldi Lines", "Service Type": "Euro-Med Service", "Transit Time": "4–5 Days", "Local Port Agent": "Grimaldi Milano", "Booking Desk": "booking@grimaldi.napoli.it"}
    ])

df = load_roro_data()

# Sidebar Interactive Controls
st.sidebar.header("Navigation Filters")

# "All Ports" functionality as requested by Medhat
origins = ["All Ports"] + sorted(list(df["Origin Port"].unique()))
destinations = ["All Destinations"] + sorted(list(df["Destination Port"].unique()))

selected_origin = st.sidebar.selectbox("Select Origin Port", origins, index=0)
selected_dest = st.sidebar.selectbox("Select Destination Port", destinations, index=0)

# Filter Logic Execution
filtered_df = df.copy()

if selected_origin != "All Ports":
    filtered_df = filtered_df[filtered_df["Origin Port"] == selected_origin]

if selected_dest != "All Destinations":
    filtered_df = filtered_df[filtered_df["Destination Port"] == selected_dest]

# UI Dynamic Text Headline
if selected_origin == "All Ports" and selected_dest == "All Destinations":
    st.subheader("📋 Showing All Available European RoRo Freight Lines")
else:
    st.subheader(f"🔍 Displaying Active Lines: {selected_origin} ➔ {selected_dest}")

# Render Interactive Data Table
if not filtered_df.empty:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
else:
    st.warning("⚠️ No direct pure RoRo lines found for this specific port pairing in the registry database. Try resetting filters to 'All Ports'.")

# Quick System Blueprint Note
st.markdown("---")
st.caption("System Operational Status: Online | Database Filter Status: Strict RoRo/PCTC Only ($0 Active API Costs)")
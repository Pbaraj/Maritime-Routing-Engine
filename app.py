import streamlit as st
import pandas as pd

# Premium global dashboard setup
st.set_page_config(page_title="EuroFreight Worldwide RoRo Engine", page_icon="🌍", layout="wide")

st.title("🚢 EuroFreight Global Macro RoRo Network")
st.markdown("### Intercontinental Pure RoRo & PCTC Directory (Strict Vehicle/Heavy Machinery Framework)")
st.markdown("---")

# Comprehensive Intercontinental Data Matrix
@st.cache_data
def load_worldwide_roro_data():
    return pd.DataFrame([
        # --- EUROPE TO MIDDLE EAST & INDIA ---
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Linea Messina", "Service Type": "Weekly Liner", "Transit Time": "7–9 Days", "Local Port Agent": "Neptune International", "Booking Desk": "gen-mgt@neptune-si.eu"},
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Jeddah (Saudi Arabia)", "Vessel Operator": "Höegh Autoliners", "Service Type": "Deep-Sea PCTC", "Transit Time": "9–11 Days", "Local Port Agent": "Centralog Koper", "Booking Desk": "mg.sikop@centralog.com"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Jebel Ali (Dubai, UAE)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Global Trade Loop", "Transit Time": "22–24 Days", "Local Port Agent": "WW Ocean Belgium", "Booking Desk": "belgium.bookings@2wglobal.com"},
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Mumbai/Chennai (India)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Eastbound PCTC Loop", "Transit Time": "28–32 Days", "Local Port Agent": "Höegh Bremen", "Booking Desk": "bremen@hoegh.com"},
        {"Origin Port": "Genoa (Italy)", "Destination Port": "Jebel Ali (Dubai, UAE)", "Vessel Operator": "Linea Messina", "Service Type": "Direct Express Liner", "Transit Time": "12–14 Days", "Local Port Agent": "Messina HQ", "Booking Desk": "info@messinaline.it"},

        # --- EUROPE TO NORTH AMERICA ---
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Baltimore (USA)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Transatlantic RoRo", "Transit Time": "10–12 Days", "Local Port Agent": "WW Ocean Germany", "Booking Desk": "germany.bookings@2wglobal.com"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "New York (USA)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Transatlantic Express", "Transit Time": "9–11 Days", "Local Port Agent": "WW Ocean Belgium", "Booking Desk": "belgium.bookings@2wglobal.com"},
        {"Origin Port": "Southampton (United Kingdom)", "Destination Port": "Brunswick/Jacksonville (USA)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Atlantic Westbound Loop", "Transit Time": "12–14 Days", "Local Port Agent": "Höegh UK", "Booking Desk": "uk@hoegh.com"},
        {"Origin Port": "Valencia (Spain)", "Destination Port": "Veracruz (Mexico)", "Vessel Operator": "Grimaldi Group", "Service Type": "Euro-Med-Am RoRo Loop", "Transit Time": "16–18 Days", "Local Port Agent": "Grimaldi España", "Booking Desk": "es.booking@grimaldi.napoli.it"},

        # --- EUROPE TO WEST AFRICA & NORTH AFRICA ---
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Lagos (Tincan/Lekki, Nigeria)", "Vessel Operator": "Sallaum Lines", "Service Type": "Direct Africa Liner", "Transit Time": "14–16 Days", "Local Port Agent": "Sallaum Belgium", "Booking Desk": "antwerp@sallaumlines.com"},
        {"Origin Port": "Rotterdam (Netherlands)", "Destination Port": "Dakar (Senegal)", "Vessel Operator": "Grimaldi Lines", "Service Type": "Euro-West Africa Service", "Transit Time": "10–12 Days", "Local Port Agent": "Grimaldi Rotterdam", "Booking Desk": "info@grimaldi.nl"},
        {"Origin Port": "Genoa (Italy)", "Destination Port": "Alexandria (Egypt)", "Vessel Operator": "Grimaldi Lines", "Service Type": "Euro-Med Short Sea", "Transit Time": "4–5 Days", "Local Port Agent": "Grimaldi Milano", "Booking Desk": "booking@grimaldi.napoli.it"},
        {"Origin Port": "Barcelona (Spain)", "Destination Port": "Tangier Med (Morocco)", "Vessel Operator": "Suardiaz RoRo Lines", "Service Type": "Daily Shuttle", "Transit Time": "1 Day", "Local Port Agent": "Suardiaz Spain", "Booking Desk": "barcelona@suardiaz.com"},

        # --- EUROPE TO ASIA & OCEANIA ---
        {"Origin Port": "Zeebrugge (Belgium)", "Destination Port": "Singapore Hub", "Vessel Operator": "EUKOR Car Carriers", "Service Type": "Eurasia PCTC", "Transit Time": "26–30 Days", "Local Port Agent": "EUKOR Belgium", "Booking Desk": "zeebrugge@eukor.com"},
        {"Origin Port": "Rotterdam (Netherlands)", "Destination Port": "Yokohama/Kobe (Japan)", "Vessel Operator": "Wallenius Wilhelmsen", "Service Type": "Global Horizon Loop", "Transit Time": "38–42 Days", "Local Port Agent": "WW Ocean Netherlands", "Booking Desk": "nl.bookings@2wglobal.com"},
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Melbourne/Sydney (Australia)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Oceania Express PCTC", "Transit Time": "42–46 Days", "Local Port Agent": "Höegh Bremen", "Booking Desk": "bremen@hoegh.com"}
    ])

df = load_worldwide_roro_data()

# Navigation panel setup
st.sidebar.header("🌍 Worldwide Routing Filters")

origins = ["All European RoRo Ports"] + sorted(list(df["Origin Port"].unique()))
destinations = ["All Global Destinations"] + sorted(list(df["Destination Port"].unique()))

selected_origin = st.sidebar.selectbox("Select European Port", origins, index=0)
selected_dest = st.sidebar.selectbox("Select Global Destination", destinations, index=0)

# Apply filters conditional logic
filtered_df = df.copy()

if selected_origin != "All European RoRo Ports":
    filtered_df = filtered_df[filtered_df["Origin Port"] == selected_origin]

if selected_dest != "All Global Destinations":
    filtered_df = filtered_df[filtered_df["Destination Port"] == selected_dest]

# Header Title UI handling
if selected_origin == "All European RoRo Ports" and selected_dest == "All Global Destinations":
    st.subheader("📋 Showing Complete Intercontinental Pure RoRo Master Matrix")
else:
    st.subheader(f"🔍 Route Discovered: {selected_origin} ➔ {selected_dest}")

# Display Interactive Output DataFrame
if not filtered_df.empty:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
else:
    st.warning("⚠️ No direct pure RoRo pairing active in the local matrix database. Try selecting 'All European RoRo Ports' to explore alternate hubs.")

st.markdown("---")
st.caption("Operational Rule: 100% Pure RoRo/PCTC Framework Isolated | Server State: Cloud Live ($0 Sandbox Costs)")
import streamlit as st
import pandas as pd

# Global setup
st.set_page_config(page_title="EuroFreight Global RoRo Network", page_icon="🌍", layout="wide")

st.title("🚢 EuroFreight Worldwide RoRo Logistics Engine")
st.markdown("### 100% Pure Roll-on/Roll-off & PCTC Directory (Vehicles, Equipment, & Wheeled Cargo Only)")
st.markdown("---")

# Comprehensive Multi-Vehicle Global Database Matrix
@st.cache_data
def load_comprehensive_roro_data():
    return pd.DataFrame([
        # --- MEDHAT'S REQUESTED PACIFIC/OCEANIA NETWORK ---
        {"Origin Port": "Kuala Lumpur / Port Klang (Malaysia)", "Destination Port": "Melbourne / Sydney (Australia)", "Vessel Operator": "Wallenius Wilhelmsen", "Eligible Cargo": "Bicycles, Motorbikes, Cars, Trucks", "Service Type": "Oceanic PCTC Liner", "Transit Time": "14–16 Days", "Local Port Agent": "WW Ocean Malaysia", "Booking Desk": "kl.bookings@2wglobal.com"},
        {"Origin Port": "Kuala Lumpur / Port Klang (Malaysia)", "Destination Port": "Brisbane / Fremantle (Australia)", "Vessel Operator": "“K” Line Car Carriers", "Eligible Cargo": "Cars, Buses, Drivable Heavy Machinery", "Service Type": "Asia-Aus Express Loop", "Transit Time": "12–15 Days", "Local Port Agent": "K-Line Klang", "Booking Desk": "roro.ops@my.kline.com"},
        
        # --- EUROPE TO MIDDLE EAST & AFRICA (Core Logistics) ---
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Aqaba (Jordan)", "Vessel Operator": "Linea Messina", "Eligible Cargo": "Heavy Trucks, Trailers, Wheeled Equipment", "Service Type": "Weekly Mediterranean Liner", "Transit Time": "7–9 Days", "Local Port Agent": "Neptune International", "Booking Desk": "gen-mgt@neptune-si.eu"},
        {"Origin Port": "Koper (Slovenia)", "Destination Port": "Jeddah (Saudi Arabia)", "Vessel Operator": "Höegh Autoliners", "Eligible Cargo": "Cars, Commercial Vans, Construction Machinery", "Service Type": "Deep-Sea PCTC", "Transit Time": "9–11 Days", "Local Port Agent": "Centralog Koper", "Booking Desk": "mg.sikop@centralog.com"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Jebel Ali (Dubai, UAE)", "Vessel Operator": "Wallenius Wilhelmsen", "Eligible Cargo": "Trams, Rail Cars, Plant Machinery, Cars", "Service Type": "Global Trade Loop", "Transit Time": "22–24 Days", "Local Port Agent": "WW Ocean Belgium", "Booking Desk": "belgium.bookings@2wglobal.com"},
        {"Origin Port": "Antwerp-Bruges (Belgium)", "Destination Port": "Lagos (Nigeria)", "Vessel Operator": "Sallaum Lines", "Eligible Cargo": "Buses, Trucks, Used Vehicles, Project Cargo", "Service Type": "Direct West Africa Liner", "Transit Time": "14–16 Days", "Local Port Agent": "Sallaum Belgium", "Booking Desk": "antwerp@sallaumlines.com"},
        
        # --- TRANSATLANTIC LOGISTICS GATEWAYS ---
        {"Origin Port": "Bremerhaven (Germany)", "Destination Port": "Baltimore / New York (USA)", "Vessel Operator": "Wallenius Wilhelmsen", "Eligible Cargo": "Agricultural Tractors, PCTC Vehicles", "Service Type": "Transatlantic RoRo Loop", "Transit Time": "10–12 Days", "Local Port Agent": "WW Ocean Germany", "Booking Desk": "germany.bookings@2wglobal.com"},
        {"Origin Port": "Southampton (United Kingdom)", "Destination Port": "Brunswick (USA)", "Vessel Operator": "Hoegh Autoliners", "Service Type": "Atlantic Westbound Trade", "Eligible Cargo": "Cars, SUVs, Travel Trailers", "Transit Time": "12–14 Days", "Local Port Agent": "Höegh UK", "Booking Desk": "uk@hoegh.com"},
        {"Origin Port": "Genoa (Italy)", "Destination Port": "Alexandria (Egypt)", "Vessel Operator": "Grimaldi Lines", "Eligible Cargo": "Commercial Fleets, Trailers, Rolling Chassis", "Service Type": "Euro-Med Short Sea", "Transit Time": "4–5 Days", "Local Port Agent": "Grimaldi Milano", "Booking Desk": "booking@grimaldi.napoli.it"}
    ])

df = load_comprehensive_roro_data()

# Navigation panel setup
st.sidebar.header("🌍 Global Navigation Network")

origins = ["All European & Asian Hubs"] + sorted(list(df["Origin Port"].unique()))
destinations = ["All Global Destinations"] + sorted(list(df["Destination Port"].unique()))

selected_origin = st.sidebar.selectbox("Select Origin Port", origins, index=0)
selected_dest = st.sidebar.selectbox("Select Destination Port", destinations, index=0)

# Filter execution
filtered_df = df.copy()

if selected_origin != "All European & Asian Hubs":
    filtered_df = filtered_df[filtered_df["Origin Port"] == selected_origin]

if selected_dest != "All Global Destinations":
    filtered_df = filtered_df[filtered_df["Destination Port"] == selected_dest]

# UI Headline State
if selected_origin == "All European & Asian Hubs" and selected_dest == "All Global Destinations":
    st.subheader("📋 Master Directory: All Active Global Pure RoRo Network Slots")
else:
    st.subheader(f"🔍 Route Query Found: {selected_origin} ➔ {selected_dest}")

# Display Output Interactive Dataframe
if not filtered_df.empty:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
else:
    st.warning("⚠️ No specific pure RoRo match is mapped in this framework's layout. Switch filters back to examine global coverage pipelines.")

st.markdown("---")
st.caption("Compliance Note: 100% Enclosed Pure Car/Truck Carrier (PCTC) Network Engine. Zero container lines mapped. Operational Cost: $0.")
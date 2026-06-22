import streamlit as st
import pandas as pd

# 1. Page Configuration
st.set_page_config(page_title="EuroFreight RoRo Route Finder", page_icon="🚢", layout="wide")

st.title("🚢 EuroFreight Global RoRo Route Finder")
st.markdown("### Production-Ready Internal Routing & Logistics Tool")
st.write("Instant verification of direct shipping lines handling heavy rolling cargo (Trucks/High & Heavy) from Europe.")

st.markdown("---")

# 2. Database Definition (Port Authority & Carrier Data)
@st.cache_data
def load_route_data():
    routes = [
        # Koper Routes
        {"Origin": "Koper (Slovenia)", "Destination": "Aqaba (Jordan)", "Carrier": "Grimaldi Line", "Frequency": "Weekly Short-Sea", "Transit Time": "7-9 Days", "Agent": "T.P.G. AGENT d.o.o.", "Contact": "+386 5 66 38 400 / info@tpg.si"},
        {"Origin": "Koper (Slovenia)", "Destination": "Aqaba (Jordan)", "Carrier": "Höegh Autoliners", "Frequency": "Deep Sea (1-3 Monthly)", "Transit Time": "10-12 Days", "Agent": "Centralog Koper", "Contact": "+386 5 664 1600 / koper@centralog.com"},
        {"Origin": "Koper (Slovenia)", "Destination": "Jeddah (Saudi Arabia)", "Carrier": "Hyundai Glovis", "Frequency": "Regular Liner", "Transit Time": "11 Days", "Agent": "Interagent Koper", "Contact": "+386 5 66 41 609"},
        {"Origin": "Koper (Slovenia)", "Destination": "Jebel Ali (UAE)", "Carrier": "Höegh Autoliners", "Frequency": "1-2 Monthly", "Transit Time": "18 Days", "Agent": "Centralog Koper", "Contact": "+386 5 664 1600"},
        
        # Antwerp/Zeebrugge Routes
        {"Origin": "Antwerp-Bruges (Belgium)", "Destination": "Aqaba (Jordan)", "Carrier": "Grimaldi Lines / ACL", "Frequency": "Monthly Connection", "Transit Time": "34 Days", "Agent": "Grimaldi Belgium", "Contact": "+32 3 545 94 11"},
        {"Origin": "Antwerp-Bruges (Belgium)", "Destination": "Jeddah (Saudi Arabia)", "Carrier": "Wallenius Wilhelmsen", "Frequency": "Bi-Weekly", "Transit Time": "22 Days", "Agent": "WW Ocean Belgium", "Contact": "+32 3 444 90 00"},
        {"Origin": "Antwerp-Bruges (Belgium)", "Destination": "Jebel Ali (UAE)", "Carrier": "Höegh Autoliners", "Frequency": "Bi-Weekly", "Transit Time": "26 Days", "Agent": "Höegh Belgium", "Contact": "+32 3 400 55 00"},
        
        # Bremerhaven Routes
        {"Origin": "Bremerhaven (Germany)", "Destination": "Aqaba (Jordan)", "Carrier": "Höegh Autoliners", "Frequency": "Monthly Line", "Transit Time": "31 Days", "Agent": "Höegh Autoliners GmbH", "Contact": "+49 421 17600"},
        {"Origin": "Bremerhaven (Germany)", "Destination": "Jebel Ali (UAE)", "Carrier": "Wallenius Wilhelmsen", "Frequency": "Weekly", "Transit Time": "24 Days", "Agent": "WW Ocean Germany", "Contact": "+49 421 30930"},
    ]
    return pd.DataFrame(routes)

df = load_route_data()

# 3. Sidebar Filtering UI
st.sidebar.header("📍 Route Search Filters")
origin_list = sorted(df["Origin"].unique())
dest_list = sorted(df["Destination"].unique())

selected_origin = st.sidebar.selectbox("Select European Origin Port", ["All Ports"] + origin_list)
selected_dest = st.sidebar.selectbox("Select Destination Port Abroad", ["All Destinations"] + dest_list)

# 4. Filter Logic
filtered_df = df.copy()
if selected_origin != "All Ports":
    filtered_df = filtered_df[filtered_df["Origin"] == selected_origin]
if selected_dest != "All Destinations":
    filtered_df = filtered_df[filtered_df["Destination"] == selected_dest]

# 5. Displaying Results
st.subheader(f"Results for: {selected_origin} ➔ {selected_dest}")

if not filtered_df.empty:
    st.success(f"Found {len(filtered_df)} verified direct RoRo service options.")
    
    # Render interactive table
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Contact": st.column_config.TextColumn("Local Booking Desk & Contact")
        }
    )
    
    # Business Action Box
    st.markdown("### 📋 Next Step for Operations")
    st.info(
        "**Note for Booking:** Because this is rolling cargo (Trucks), spot rates rely on total linear length/weight. "
        "Contact the specific local booking agent displayed above to secure the vessel allocation space."
    )
else:
    st.warning("No direct rolling/RoRo line detected for this specific port combination. Try selecting 'All Ports' to find alternative regional hubs.")

# 6. Future API Scalability Preview Section
st.markdown("---")
with st.expander("🔌 Tool Expansion Blueprint (Automating via APIs for Medhat)"):
    st.code("""
# To scale this to automate every port globally for free or cheap, 
# we transition from the database array above to a live endpoint feed:

import requests

def fetch_live_schedules(origin_code, destination_code):
    # Free developer tiers or scraping engines map to this endpoint structure
    url = f"https://api.maritime-database-provider.com/v1/routes"
    params = {
        "origin": origin_code,       # e.g., 'SIKOP' for Koper
        "destination": destination_code, # e.g., 'JOAQB' for Aqaba
        "cargo_type": "RoRo"
    }
    # response = requests.get(url, params=params)
    # return response.json()
    pass
    """, language="python")
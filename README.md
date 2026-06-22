# 🚢 EuroFreight Global RoRo Route Finder

An internal operational logistics engine and dashboard prototype designed to map, filter, and verify direct **Roll-on/Roll-off (RoRo)** shipping lines handling wheeled rolling cargo (Heavy Trucks, High & Heavy units) out of European transport clusters to global ports abroad.

---

## 📍 Core Solution: Koper to Aqaba Transit

The prototype contains verified, production-ready routing metrics mapping the **Port of Koper (Slovenia)** directly to the **Port of Aqaba (Jordan)**:
* **Linea Messina:** Weekly scheduled loops (Transit: 7–9 Days) | *Agent:* Neptune International Shipping
* **Höegh Autoliners:** Deep-Sea Oceanic Liner (Transit: 10–12 Days) | *Agent:* Centralog Koper

---

## 🛠️ Feature Overview

* **Dynamic Filtering Hub:** Filter routes instantly by European origin port or global destination targets.
* **Operational Briefing Integration:** Provides embedded booking phone numbers and email channels directly alongside line entries.
* **Production Deployment Blueprint:** Contains software hooks built to consume live global API matrices (SeaRates, Datalastic, Linescape).

---

## 🚀 Native Workstation Deployment

This system runs isolated inside an **Anaconda (Conda)** virtual sandbox to prevent dependency conflicts.

### 1. Environment Initialization
Open your Anaconda Prompt, navigate to the target directory, and spin up the runtime stack:
```bash
# Create and activate the micro-environment
conda create -n maritime_tool python=3.10 -y
conda activate maritime_tool

# Inject production packages
pip install streamlit pandas

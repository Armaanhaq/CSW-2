import streamlit as st
from app_model.session import require_login
from app_model.data import load_dataset

st.set_page_config(page_title="Data Explorer | QuakeScope", page_icon="🗂️", layout="wide")
require_login()
st.title("🗂️ Earthquake data explorer")
st.caption("Search and filter individual earthquake records. Download the exact filtered table as CSV.")
choice = st.selectbox("Choose a dataset", ["Engineered dataset", "Original dataset"])
df = load_dataset("earthquakes_enriched.csv" if choice == "Engineered dataset" else "earthquakes_raw.csv").copy()
col1,col2,col3 = st.columns([2,1,1])
with col1:
    search = st.text_input("Search place name", placeholder="e.g. Alaska, Japan, Fiji")
with col2:
    min_mag = float(df["mag"].min())
    max_mag = float(df["mag"].max())
    mag_range = st.slider("Magnitude range", min_value=min_mag, max_value=max_mag, value=(min_mag,max_mag))
with col3:
    tsunami_only = st.checkbox("Tsunami flag only")
filtered = df[df["mag"].between(mag_range[0],mag_range[1])]
if search:
    filtered = filtered[filtered["place"].str.contains(search, case=False, na=False)]
if tsunami_only:
    filtered = filtered[filtered["tsunami"] == 1]
st.write(f"Showing **{len(filtered):,}** of **{len(df):,}** records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button("⬇️ Download filtered CSV", data=filtered.to_csv(index=False).encode("utf-8"), file_name="quakescope_filtered.csv", mime="text/csv")

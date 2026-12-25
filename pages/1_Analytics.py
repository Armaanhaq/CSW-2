import streamlit as st
import plotly.express as px
from app_model.session import require_login
from app_model.data import load_dataset
from app_model.analytics import headline_metrics

st.set_page_config(page_title="Analytics | QuakeScope", page_icon="📈", layout="wide")
require_login()
st.title("📈 Earthquake analytics")
st.caption("Explore patterns in the supplied earthquake records. Use the selector to compare the original and engineered datasets.")
choice = st.radio("Dataset", ["Engineered dataset", "Original dataset"], horizontal=True)
filename = "earthquakes_enriched.csv" if choice == "Engineered dataset" else "earthquakes_raw.csv"
df = load_dataset(filename)
if df.empty:
    st.warning("No records are available.")
    st.stop()
metrics = headline_metrics(df)
a,b,c,d = st.columns(4)
a.metric("Events", f"{metrics['events']:,}")
b.metric("Average magnitude", metrics["average_magnitude"])
c.metric("Maximum magnitude", metrics["maximum_magnitude"])
d.metric("Tsunami flags", metrics["tsunami_events"])
left,right = st.columns(2)
with left:
    st.subheader("Magnitude distribution")
    fig = px.histogram(df, x="mag", nbins=24, color_discrete_sequence=["#38bdf8"], template="plotly_dark")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=360)
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Depth vs magnitude")
    fig = px.scatter(df, x="depth_km", y="mag", color="mag_type", hover_name="place", template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Safe)
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=360)
    st.plotly_chart(fig, use_container_width=True)
if "region" in df.columns:
    st.subheader("Events by region")
    region_counts = df["region"].value_counts().head(12).reset_index()
    region_counts.columns = ["region", "events"]
    fig = px.bar(region_counts, x="events", y="region", orientation="h", template="plotly_dark", color="events", color_continuous_scale="Teal")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=430, yaxis={"categoryorder":"total ascending"})
    st.plotly_chart(fig, use_container_width=True)
st.info("Interpretation note: this is a 500-record sample supplied with the course project, not a complete catalogue of all earthquakes.")

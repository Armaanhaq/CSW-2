import streamlit as st
import plotly.express as px
from app_model.session import require_login
from app_model.data import DATA_DIR
import pandas as pd

st.set_page_config(page_title="Regional insights | QuakeScope", page_icon="🌐", layout="wide")
require_login()
st.title("🌐 Regional profiles")
st.caption("A second, engineered dataset summarising the original event records by the location label.")
summary = pd.read_csv(DATA_DIR / "regional_profiles.csv")
summary = summary.sort_values("event_count", ascending=False)
st.dataframe(summary, use_container_width=True, hide_index=True)
left,right = st.columns(2)
with left:
    fig = px.bar(summary.head(12), x="region", y="event_count", title="Number of events by region", template="plotly_dark", color="event_count", color_continuous_scale="Teal")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis_tickangle=-35)
    st.plotly_chart(fig, use_container_width=True)
with right:
    fig = px.scatter(summary, x="average_depth_km", y="average_magnitude", size="event_count", hover_name="region", title="Average depth vs average magnitude", template="plotly_dark", color="average_magnitude", color_continuous_scale="Ice")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
st.caption("Region is a simple label extracted from the place text; it is not a formal tectonic or geographic classification.")
st.download_button("Download regional profiles", summary.to_csv(index=False).encode("utf-8"), "regional_profiles.csv", "text/csv")

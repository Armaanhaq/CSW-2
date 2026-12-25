import streamlit as st
from app_model.session import require_login
from app_model.db import connect_database
from app_model.records import get_records, add_record, update_magnitude, delete_record

st.set_page_config(page_title="Manage records | QuakeScope", page_icon="🛠️", layout="wide")
require_login()
st.title("🛠️ Manage event records")
st.caption("This page preserves the original demo's create, read, update and delete workflow using SQLite.")
conn = connect_database()
search = st.text_input("Find records by place")
records = get_records(conn, search)
st.dataframe(records, use_container_width=True, hide_index=True)
st.caption(f"{len(records):,} matching records")
add_tab, edit_tab, delete_tab = st.tabs(["Add event", "Edit magnitude", "Delete event"])
with add_tab:
    with st.form("add_event_form"):
        event_time = st.text_input("Time (YYYY-MM-DD HH:MM:SS)", "2026-12-16 12:00:00")
        place = st.text_input("Place", "Example location")
        mag = st.number_input("Magnitude", min_value=0.0, max_value=10.0, value=3.0, step=0.1)
        mag_type = st.text_input("Magnitude type", "ml")
        depth = st.number_input("Depth (km)", min_value=0.0, value=10.0, step=1.0)
        significance = st.number_input("Significance", min_value=0, value=100, step=1)
        tsunami = st.selectbox("Tsunami flag", [0,1])
        if st.form_submit_button("Add event"):
            if place.strip() and event_time.strip():
                add_record(conn, {"time":event_time,"place":place,"mag":mag,"mag_type":mag_type,"depth_km":depth,"significance":int(significance),"tsunami":int(tsunami)})
                st.success("Event added to the local SQLite records table.")
                st.rerun()
            else:
                st.error("Time and place are required.")
with edit_tab:
    ids = records["row_id"].tolist() if not records.empty else []
    if ids:
        selected_id = st.selectbox("Choose row ID", ids)
        current = float(records.loc[records["row_id"] == selected_id, "mag"].iloc[0])
        new_mag = st.number_input("Updated magnitude", min_value=0.0, max_value=10.0, value=current, step=0.1)
        if st.button("Save magnitude change"):
            update_magnitude(conn, int(selected_id), float(new_mag))
            st.success("Record updated.")
            st.rerun()
    else:
        st.info("No matching rows to edit.")
with delete_tab:
    ids = records["row_id"].tolist() if not records.empty else []
    if ids:
        selected_delete = st.selectbox("Choose row ID to delete", ids, key="delete_row_id")
        confirm = st.checkbox("I understand this deletes the selected local database row.")
        if st.button("Delete selected event", disabled=not confirm):
            delete_record(conn, int(selected_delete))
            st.success("Record deleted.")
            st.rerun()
    else:
        st.info("No matching rows to delete.")
conn.close()

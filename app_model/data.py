"""Load, validate and enrich the project's CSV datasets."""
from pathlib import Path
import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent.parent / "DATA"
REQUIRED_COLUMNS = ["time", "place", "mag", "mag_type", "depth_km", "significance", "tsunami"]

@st.cache_data(show_spinner=False)
def _read_dataset(filename, modified_time):
    path = DATA_DIR / filename
    frame = pd.read_csv(path)
    if "time" in frame.columns:
        frame["time"] = pd.to_datetime(frame["time"], errors="coerce")
    return frame

def load_dataset(filename="earthquakes_enriched.csv"):
    path = DATA_DIR / filename
    return _read_dataset(filename, path.stat().st_mtime)

def validate_dataset(frame):
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        return False, "Missing required columns: " + ", ".join(missing)
    if frame.empty:
        return False, "The uploaded file has no data rows."
    if pd.to_numeric(frame["mag"], errors="coerce").notna().sum() == 0:
        return False, "The mag column must contain numeric values."
    return True, "Dataset structure looks good."

def prepare_upload(uploaded_file):
    frame = pd.read_csv(uploaded_file)
    valid, message = validate_dataset(frame)
    if not valid:
        raise ValueError(message)
    frame["mag"] = pd.to_numeric(frame["mag"], errors="coerce")
    frame["depth_km"] = pd.to_numeric(frame["depth_km"], errors="coerce")
    frame["tsunami"] = pd.to_numeric(frame["tsunami"], errors="coerce").fillna(0).astype(int)
    frame = frame.dropna(subset=["mag", "place"])
    return frame

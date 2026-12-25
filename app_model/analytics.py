"""Small reusable calculations for earthquake summaries."""
import pandas as pd

def headline_metrics(frame):
    if frame.empty:
        return {"events": 0, "average_magnitude": 0, "maximum_magnitude": 0, "tsunami_events": 0}
    return {
        "events": int(len(frame)),
        "average_magnitude": round(float(frame["mag"].mean()), 2),
        "maximum_magnitude": round(float(frame["mag"].max()), 2),
        "tsunami_events": int(frame["tsunami"].fillna(0).sum()),
    }

def magnitude_label(value):
    if value >= 5:
        return "5.0+ — stronger event"
    if value >= 4:
        return "4.0–4.9 — moderate event"
    return "Below 4.0 — lower magnitude in this dataset"

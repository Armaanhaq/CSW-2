"""Create the engineered and regional-summary datasets from the raw CSV."""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "DATA"

def get_region(place):
    text = str(place).strip()
    if "," in text:
        return text.rsplit(",", 1)[-1].strip()
    lower = text.lower()
    labels = {"fiji":"Fiji region", "alaska":"Alaska", "indian ridge":"Indian Ocean Ridge",
              "atlantic ridge":"Atlantic Ridge", "solomon":"Solomon Islands",
              "japan":"Japan", "indonesia":"Indonesia"}
    for key, label in labels.items():
        if key in lower:
            return label
    return "Other / offshore"

def main():
    frame = pd.read_csv(DATA_DIR / "earthquakes_raw.csv")
    dates = pd.to_datetime(frame["time"], errors="coerce")
    frame["event_date"] = dates.dt.strftime("%Y-%m-%d")
    frame["event_month"] = dates.dt.strftime("%Y-%m")
    frame["day_of_week"] = dates.dt.day_name()
    frame["region"] = frame["place"].apply(get_region)
    frame["magnitude_band"] = pd.cut(frame["mag"], [-float("inf"),3,4,5,float("inf")], labels=["Below 3.0","3.0–3.9","4.0–4.9","5.0+"]).astype(str)
    frame["depth_band"] = pd.cut(frame["depth_km"], [-float("inf"),70,300,float("inf")], labels=["Shallow","Intermediate","Deep"]).astype(str)
    frame.to_csv(DATA_DIR / "earthquakes_enriched.csv", index=False)
    summary = frame.groupby("region", dropna=False).agg(
        event_count=("mag","size"), average_magnitude=("mag","mean"), maximum_magnitude=("mag","max"),
        average_depth_km=("depth_km","mean"), tsunami_events=("tsunami","sum")
    ).reset_index().sort_values("event_count", ascending=False)
    summary.to_csv(DATA_DIR / "regional_profiles.csv", index=False)
    print(f"Created enriched dataset ({len(frame)} rows) and regional profiles ({len(summary)} rows).")

if __name__ == "__main__":
    main()

"""Optional refresh: fetch recent earthquake events from the USGS public API."""
from pathlib import Path
import pandas as pd
import requests

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
PARAMS = {"format":"geojson", "minmagnitude":2.5, "limit":500, "orderby":"time"}
DATA_DIR = Path(__file__).resolve().parent / "DATA"

def fetch_events():
    response = requests.get(URL, params=PARAMS, timeout=20)
    response.raise_for_status()
    return response.json()

def main():
    payload = fetch_events()
    frame = pd.json_normalize(payload["features"], sep="_")
    frame["depth_km"] = frame["geometry_coordinates"].apply(lambda coordinates: coordinates[2])
    frame["time"] = pd.to_datetime(frame["properties_time"], unit="ms").dt.strftime("%Y-%m-%d %H:%M:%S")
    frame = frame.rename(columns={
        "properties_place":"place", "properties_mag":"mag", "properties_magType":"mag_type",
        "properties_sig":"significance", "properties_tsunami":"tsunami"
    })
    columns = ["time","place","mag","mag_type","depth_km","significance","tsunami"]
    frame = frame[columns].dropna(subset=["mag","place"])
    DATA_DIR.mkdir(exist_ok=True)
    frame.to_csv(DATA_DIR / "earthquakes_raw.csv", index=False)
    print(f"Saved {len(frame)} current events to DATA/earthquakes_raw.csv")
    print("Then run: python build_datasets.py")

if __name__ == "__main__":
    try:
        main()
    except requests.RequestException as error:
        print("The USGS service could not be reached:", error)

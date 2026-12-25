import streamlit as st
from app_model.session import require_login
from app_model.data import prepare_upload

st.set_page_config(page_title="Dataset lab | QuakeScope", page_icon="🧪", layout="wide")
require_login()
st.title("🧪 Dataset lab")
st.caption("Try a new earthquake CSV. The file is checked before any analysis is attempted.")
st.markdown("Required columns: `time`, `place`, `mag`, `mag_type`, `depth_km`, `significance`, `tsunami`.")
upload = st.file_uploader("Upload an earthquake CSV", type=["csv"])
if upload is not None:
    try:
        df = prepare_upload(upload)
        st.success(f"Dataset accepted: {len(df):,} rows and {len(df.columns)} columns.")
        a,b,c = st.columns(3)
        a.metric("Rows", f"{len(df):,}")
        b.metric("Average magnitude", round(float(df["mag"].mean()),2))
        c.metric("Maximum magnitude", round(float(df["mag"].max()),2))
        st.dataframe(df.head(100), use_container_width=True, hide_index=True)
        st.download_button("Download validated dataset", df.to_csv(index=False).encode("utf-8"), "validated_earthquake_dataset.csv", "text/csv")
    except Exception as error:
        st.error(f"Could not use this file: {error}")
else:
    st.info("Upload a CSV to validate it and preview its first 100 rows. Uploaded files are not automatically committed to Git.")

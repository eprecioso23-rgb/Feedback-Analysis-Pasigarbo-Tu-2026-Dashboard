import streamlit as st

st.set_page_config(
    page_title="Pasigarbo sa ADSSU Dashboard",
    page_icon="🎉",
    layout="wide"
)

st.title("Pasigarbo sa ADSSU")
st.subheader("Participant Experience and Satisfaction Dashboard")

st.info(
    "Starter application only. Connect an approved, anonymized dataset "
    "and implement the analysis modules before presenting live results."
)

st.metric("Dataset status", "Not connected")
st.metric("K-Means status", "Pending")

st.markdown(
    "Use the documentation in the `docs/` folder to guide data preparation, "
    "analysis, privacy safeguards, and dashboard development."
)

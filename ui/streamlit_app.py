
import streamlit as st, requests, os

API = os.getenv("API_BASE_URL", "http://localhost:8000")

st.title("Audit Log Viewer")

org = st.text_input("Org ID")
app_id = st.text_input("App ID")
tag = st.text_input("Risk Tag")

if st.button("Search"):
    params = {}
    if org: params["org_id"] = org
    if app_id: params["app_id"] = app_id
    if tag: params["risk_tag"] = tag
    res = requests.get(f"{API}/events", params=params).json()
    st.write("Total:", res.get("total", 0))
    st.dataframe(res.get("items", []))

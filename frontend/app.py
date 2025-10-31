import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF Comparator", layout="centered")
st.title("PDF Comparator with PostgreSQL")

# Step 1: Select Operation
option = st.radio(
    "Choose an action:",
    ["Compare PDFs", "Fetch Report"],
    index=0,
    horizontal=True
)

# Step 2: If Compare PDFs
if option == "Compare PDFs":
    file1 = st.file_uploader("Upload Old PDF", type=["pdf"], key="old_pdf")
    file2 = st.file_uploader("Upload New PDF", type=["pdf"], key="new_pdf")

    if st.button("Run Comparison"):
        if file1 and file2:
            files = {"file1": file1, "file2": file2}
            with st.spinner("🔎 Comparing PDFs..."):
                res = requests.post(f"{API_URL}/compare-pdfs/", files=files)
                if res.status_code == 200:
                    data = res.json()
                    st.success("✅ Comparison complete")
                    df = pd.DataFrame([data])  # Put dict into DataFrame
                    st.table(df)               # Display as table
                else:
                    st.error("❌ Error while comparing PDFs")
        else:
            st.warning("⚠️ Please upload both PDFs first!")

# Step 3: If Fetch Report
elif option == "Fetch Report":
    report_id = st.text_input("Enter Report ID (UUID):")
    if st.button("Get Report"):
        if report_id:
            with st.spinner("📥 Fetching report..."):
                res = requests.get(f"{API_URL}/reports/{report_id}")
                if res.status_code == 200:
                    data = res.json()
                    st.success("📊 Report fetched successfully")
                    df = pd.DataFrame([data])
                    st.table(df)
                else:
                    st.error("❌ Report not found")

import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.title("🩺 AI Medical Assistant")

# Upload PDF
uploaded_file = st.file_uploader("Upload Medical PDF", type=["pdf"])

if uploaded_file:
    files = {"file": uploaded_file.getvalue()}
    response = requests.post(f"{BACKEND_URL}/upload", files=files)

    st.success(response.json()["message"])


# Ask Question
query = st.text_input("Ask a medical question")

if st.button("Ask"):
    response = requests.get(f"{BACKEND_URL}/ask", params={"query": query})
    data = response.json()

    st.write("### Answer:")
    st.write(data["answer"])
    st.warning(data["disclaimer"])
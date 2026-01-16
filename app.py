import streamlit as st
import requests

# --------------------------------------------------
# Configuration
# --------------------------------------------------
BACKEND_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="Gemini AI",
    layout="centered"
)

st.title("Gemini AI")
st.caption("Ask a question and get a direct answer")

# --------------------------------------------------
# Input
# --------------------------------------------------
user_input = st.text_input("Enter your prompt", placeholder="Type your question here...")

# --------------------------------------------------
# Submit Button
# --------------------------------------------------
if st.button("Generate Answer") and user_input.strip():

    payload = {
        "message": user_input,
        "history": []
    }

    with st.spinner("Generating response..."):
        try:
            response = requests.post(BACKEND_URL, json=payload, timeout=60)
            response.raise_for_status()
            answer = response.json()["reply"]

        except requests.exceptions.RequestException as e:
            answer = f"Backend error: {e}"

    # --------------------------------------------------
    # Output (ONLY answer)
    # --------------------------------------------------
    st.subheader("Answer")
    st.write(answer)

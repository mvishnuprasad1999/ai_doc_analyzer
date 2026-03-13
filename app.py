"""
Streamlit frontend for AI ID Fraud Detection System.
"""

import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/analyze"

st.set_page_config(
    page_title="AI ID Fraud Detector",
    page_icon="🪪",
    layout="centered",
)

st.title("🪪 AI ID Fraud Detection System")
st.write("Upload an ID document image to check for signs of forgery or tampering.")

uploaded_file = st.file_uploader(
    "Upload ID Image",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG, PNG (max 10MB)",
)

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Document", use_column_width=True)

    if st.button("🔍 Analyze Document", type="primary"):
        with st.spinner("Analyzing document — this may take a moment..."):
            try:
                response = requests.post(
                    API_URL,
                    files={"file": (uploaded_file.name, uploaded_file.getvalue())},
                    timeout=120,
                )
                response.raise_for_status()
                result = response.json()

            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to the analysis server. Make sure the backend is running.")
                st.stop()

            except requests.exceptions.HTTPError as e:
                detail = response.json().get("detail", str(e))
                st.error(f"❌ Server error: {detail}")
                st.stop()

            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
                st.stop()

        st.success("✅ Analysis complete!")

        # --- Metrics Row ---
        col1, col2 = st.columns(2)
        ela_score = result.get("ela_score", 0)
        col1.metric("Image Tampering Score (ELA)", ela_score)
        col2.metric("Extracted Text Length", result.get("text_length", 0))

        # --- ELA Score Risk Indicator ---
        if ela_score < 30:
            st.success("🟢 ELA score is LOW — image appears unmodified.")
        elif ela_score < 80:
            st.warning("🟡 ELA score is MEDIUM — some signs of possible editing.")
        else:
            st.error("🔴 ELA score is HIGH — image likely tampered with.")

        # --- OCR Text ---
        with st.expander("📄 Extracted Text from Document"):
            ocr_text = result.get("ocr_text", "").strip()
            st.text(ocr_text if ocr_text else "No text could be extracted.")

        # --- AI Analysis ---
        st.subheader("🤖 AI Fraud Analysis")
        ai_analysis = result.get("ai_analysis", "No analysis available.")
        st.markdown(ai_analysis)
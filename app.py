
import streamlit as st
import os
import tempfile

st.set_page_config(
    page_title="Private AI Studio",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #10131c;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton button {
    width: 100%;
    border-radius: 12px;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 Private AI Studio")
st.subheader("AI Photo & Video Editing Studio")

st.info("यह वेबसाइट आपके निजी इस्तेमाल के लिए बनाई गई है।")

st.markdown("### 📸 Step 1: फोटो अपलोड करें")

photo = st.file_uploader(
    "अपनी या अनुमति प्राप्त व्यक्ति की फोटो चुनें",
    type=["jpg", "jpeg", "png"]
)

if photo:
    st.image(photo, caption="Uploaded Photo",
             width=250)

st.markdown("### 🎥 Step 2: वीडियो अपलोड करें")

video = st.file_uploader(
    "अपना वीडियो चुनें",
    type=["mp4", "mov", "avi"]
)

if video:
    st.video(video)

st.markdown("---")
st.markdown("### 🔐 सुरक्षा और अनुमति")

consent = st.checkbox(
    "मैं पुष्टि करता हूं कि मुझे इस फोटो और वीडियो में दिख रहे व्यक्तियों के चेहरे इस्तेमाल करने की अनुमति है।"
)

st.markdown("### ⚙️ Processing Settings")

quality = st.selectbox(
    "वीडियो क्वालिटी",
    ["720p", "1080p", "Original"]
)

watermark = st.checkbox(
    "तैयार वीडियो पर AI Generated लेबल रखें",
    value=True
)

if st.button("🚀 Start AI Processing"):

    if not photo or not video:
        st.error("पहले फोटो और वीडियो दोनों अपलोड करें।")

    elif not consent:
        st.warning("पहले अनुमति की पुष्टि करें।")

    else:
        st.info(
            "अपलोड सफल है! यह शुरुआती संस्करण है। "
            "AI Face Processing इंजन अभी जोड़ना बाकी है।"
        )

st.markdown("---")
st.caption("Private AI Studio | Personal Use Only")

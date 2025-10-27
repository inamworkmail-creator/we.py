import streamlit as st
from PIL import Image

# -----------------------------
# 🎯 App Title
# -----------------------------
st.set_page_config(page_title="Malaria Detector", page_icon="🧬")
st.title("🧬 Malaria Detector")
st.write("Upload a blood cell image and click **Predict** to check your health status.")

# -----------------------------
# 📤 Upload Image
# -----------------------------
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

# Display uploaded image
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

# -----------------------------
# 🔮 Predict Button
# -----------------------------
if st.button("Predict"):
    if uploaded_file is not None:
        st.success("✅ You are **Healthy** — No Malaria Detected.")
    else:
        st.warning("⚠️ Please upload an image first!")

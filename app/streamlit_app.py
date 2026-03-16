import streamlit as st
import requests

st.set_page_config(
    page_title="YouTube Virality Predictor",
    page_icon="🔥",
    layout="centered"
)

# Title Section
st.title("🔥 YouTube Virality Predictor")
st.markdown(
    "Predict whether a YouTube video is **likely to go viral** based on engagement metrics."
)

st.divider()

# Input Section
st.subheader("Video Metrics")

col1, col2 = st.columns(2)

with col1:
    likes = st.number_input("👍 Likes", min_value=0, step=100)
    title_length = st.number_input("📝 Title Length", min_value=1)

with col2:
    comment_count = st.number_input("💬 Comment Count", min_value=0, step=10)
    tag_count = st.number_input("🏷 Tag Count", min_value=0)

publish_hour = st.slider("⏰ Publish Hour", 0, 23, 12)

st.divider()

# Prediction Button
if st.button("🚀 Predict Virality"):

    data = {
        "likes": likes,
        "comment_count": comment_count,
        "title_length": title_length,
        "tag_count": tag_count,
        "publish_hour": publish_hour
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=data)
        result = response.json()

        if result["viral_prediction"] == 1:
            st.success("🔥 This video is likely to go **VIRAL**")
            st.balloons()
        else:
            st.error("📉 This video is **unlikely to go viral**")

    except:
        st.error("Backend API is not running. Start FastAPI server first.")

st.divider()

st.caption("Built using Machine Learning, FastAPI, and Streamlit")
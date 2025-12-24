import streamlit as st
import pandas as pd
import pickle

# Load data
popular = pickle.load(open('popular.pkl', 'rb'))

st.markdown("""
    <div style="background-color:#1E90FF;padding:30px;border-radius:10px">
        <h1 style="color:white;text-align:center;">📚 Welcome to My Book Recommendation System 📚</h1>
        <h4 style="color:white;text-align:center;">MY book recommendation app</h4>
    </div>
""", unsafe_allow_html=True)


# -------- SHOW BOOKS ROW-WISE (4 per row) --------
for i in range(0, len(popular), 4):
    cols = st.columns(4)

    for col, idx in zip(cols, range(i, min(i + 4, len(popular)))):
        with col:
            st.image(popular.iloc[idx]['Image-URL-M'], use_container_width=True)
            st.markdown(f"**{popular.iloc[idx]['Book-Title']}**")
            st.markdown(f"_by {popular.iloc[idx]['Book-Author']}_")

st.markdown("### 👨‍💻 Created by Anish Sharma ")





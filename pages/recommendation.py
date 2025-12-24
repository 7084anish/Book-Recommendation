import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load preprocessed data (ensure these files exist in the same directory)
pt = pickle.load(open('pt.pkl', 'rb'))  # pivot table with book titles
Books = pickle.load(open('books.pkl', 'rb'))  # original books dataframe
similarity_scores = pickle.load(open('similarity_scores.pkl', 'rb'))  # similarity matrix

# Recommendation function
def recommend(book_name):
    index = np.where(pt.index == book_name)[0][0]
    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:8]  # top 4 similar books

    data = []
    for i in similar_items:
        item = []
        temp_df = Books[Books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
        data.append(item)

    return data

# Streamlit UI
# Streamlit UI
st.markdown("""
    <div style="background-color:#1E90FF;padding:30px;border-radius:10px">
        <h1 style="color:white;text-align:center;">📚 Find Recommend📚</h1>
        <h4 style="color:white;text-align:center;"> book recommendation</h4>
    </div>
""", unsafe_allow_html=True)
selected_book = st.selectbox(
    "Select a book to get recommendations:",
    pt.index
)
recommendations = []
if st.button("Recommend"):
    recommendations = recommend(selected_book)
    st.subheader("You may also like:")

for i in range(0, len(recommendations), 4):
    cols = st.columns(4)

    for col, rec in zip(cols, recommendations[i:i+4]):
        title, author, image_url = rec
        with col:
            st.image(image_url, use_container_width=True)
            st.markdown(f"**{title}**")
            st.markdown(f"_by {author}_")
                
st.markdown("Created by Anish Sharma")
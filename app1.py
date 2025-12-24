import streamlit as st

pages = {
    "50 Top Book": [
        st.Page("app.py", title="Top Book")
       
    ],
    "Recomended": [
        st.Page("pages/recommendation.py", title="Recomended Books")
        
    ]
}

pg = st.navigation(pages, position="top")
pg.run()

import streamlit as st
import pandas as pd

st.title("CSV SQL Query")

file = st.file_uploader("Upload CSV", type="csv")

if file:
    df = pd.read_csv(file)
    st.dataframe(df)

    query = st.text_input("Enter SQL Query")

    if st.button("Execute"):
        if query.lower().startswith("select *"):
            st.dataframe(df)
        else:
            st.write("Enter SELECT * FROM data")

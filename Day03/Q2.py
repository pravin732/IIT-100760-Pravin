
import streamlit as st
import pandas as pd
from datetime import datetime
import os

if not os.path.exists("users.csv"):
    pd.DataFrame(columns=["userid", "password"]).to_csv("users.csv", index=False)

if not os.path.exists("userfiles.csv"):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv("userfiles.csv", index=False)

if "user" not in st.session_state:
    st.session_state.user = ""

st.title("CSV Management System")

if st.session_state.user == "":

    menu = st.sidebar.selectbox("Menu", ["Home", "Login", "Register"])

    if menu == "Home":
        st.write("Welcome to CSV Management System")

    elif menu == "Register":
        userid = st.text_input("User ID")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            users = pd.read_csv("users.csv")

            if userid and password and userid not in users["userid"].values:
                users.loc[len(users)] = [userid, password]
                users.to_csv("users.csv", index=False)
                st.success("Registration Successful")
            else:
                st.error("User already exists")

    elif menu == "Login":
        userid = st.text_input("User ID")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            users = pd.read_csv("users.csv")

            if ((users["userid"] == userid) & (users["password"] == password)).any():
                st.session_state.user = userid
                st.rerun()
            else:
                st.error("Invalid Login")

else:

    menu = st.sidebar.selectbox("Menu", ["Explore CSV", "See History", "Logout"])

    if menu == "Explore CSV":
        file = st.file_uploader("Upload CSV", type="csv")

        if file:
            df = pd.read_csv(file)
            st.dataframe(df)

            if st.button("Save History"):
                history = pd.read_csv("userfiles.csv")

                history.loc[len(history)] = [
                    st.session_state.user,
                    file.name,
                    datetime.now()
                ]

                history.to_csv("userfiles.csv", index=False)
                st.success("History Saved")

    elif menu == "See History":
        history = pd.read_csv("userfiles.csv")
        history = history[history["userid"] == st.session_state.user]
        st.dataframe(history)

    elif menu == "Logout":
        st.session_state.user = ""
        st.success("Thank You!")
        st.rerun()

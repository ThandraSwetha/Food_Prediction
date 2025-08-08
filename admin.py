import streamlit as st 
import pymongo 
import requests
import pandas as pd
client = pymongo.MongoClient("mongodb://localhost:27017")



db = client["Food_database"]
collection = db["login"]


st.markdown(
    """
    <style>
    html, body, [data-testid="stApp"] {
        background-image: url("https://tse4.mm.bing.net/th/id/OIP.GZUaeBKPAWRG1-Q5FldQ4gHaLH?w=960&h=1440&rs=1&pid=ImgDetMain&o=7&rm=3");
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
        background-attachment: fixed;
        width : 110vw;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.title("Admin Page")

# user--> name , food --> 
st.sidebar.text_input("Username")
st.sidebar.text_input("Password")

result = st.button("Show Details")
if result:
    for i in collection.find():
        username = i["Username"]
        food = i["Food"]

        st.markdown(
            f"<span style='color:#F90B7A; font-weight:bold'>{username}</span> : "
            f"<span style='color:#7376FE; font-weight:bold'>{food}</span>",
            unsafe_allow_html=True
        )


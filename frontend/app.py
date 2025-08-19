import streamlit as st
import requests
st.header("Welcome to NutraBot")
URL="http://127.0.0.1:8000"

input=st.text_input("Enter your query")
if st.button("Answer"):
    payload=dict(input=f"{input}")
    response=requests.post(f"{URL}/query",data=payload)
    #st.write(response)
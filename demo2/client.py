import requests
import streamlit as st


def get_gemini_response(input_text):
    response=requests.post("http://localhost:8000/joke/invoke",
    json={'input':{'topic':input_text}})

    breakpoint()
    return response.json()['output']

def get_deepseek_response(input_text):
    response=requests.post(
    "http://localhost:8000/interesting/invoke",
    json={'input':{'topic':input_text}})
    breakpoint()
    return response.json()['output']

    ## streamlit framework

st.title('Langchain Demo With  API')
input_text1=st.text_input("Tell me a joke on")
input_text2=st.text_input("Tell me an interesting things about")

if input_text1:
    st.write(get_gemini_response(input_text1))

if input_text2:
    st.write(get_deepseek_response(input_text2))
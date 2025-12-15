from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import GoogleGenerativeAI 
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()
os.environ['LANGSMITH_TRACING']='true'
os.environ['LANGSMITH_API_KEY']= os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGSMITH_PROJECT']= 'practice'

os.environ['GOOGLE_API_KEY']= os.getenv('GEMINI_API_KEY')

#  prompt template
prompt=ChatPromptTemplate.from_messages(
  [
    ('system','you are a helpful assistant. Please respond to the user query.'),
    ('user','Question: {question}')
  ]
)

# streamlit template
st.title('Langchain using Gemini 2.0 flash')
input_text=st.text_input("Search the topic")


llm=GoogleGenerativeAI(model= 'gemini-2.0-flash')
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
  st.write(chain.invoke({'question': input_text}))
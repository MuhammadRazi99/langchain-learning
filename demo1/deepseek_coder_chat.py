from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()
os.environ['LANGSMITH_TRACING']='true'
os.environ['LANGSMITH_API_KEY']= os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGSMITH_PROJECT']= 'practice'

#  prompt template
prompt=ChatPromptTemplate.from_messages(
  [
    ('system','you are a helpful assistant. Please respond to the user query.'),
    ('user','Question: {question}')
  ]
)

# streamlit template
st.title('Langchain using deepseek coder')
input_text=st.text_input("Search the topic")


llm=OllamaLLM(model= 'granite3-dense:2b')
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
  st.write(chain.invoke({'question': input_text}))
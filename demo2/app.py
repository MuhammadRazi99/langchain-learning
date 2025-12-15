from fastapi import FastAPI, HTTPException
from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAI
from langserve import add_routes
import uvicorn
import os
from dotenv import load_dotenv
from langchain_ollama.llms import OllamaLLM
from pydantic import BaseModel

load_dotenv()

os.environ['LANGSMITH_TRACING']='true'
os.environ['LANGSMITH_API_KEY']= os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGSMITH_PROJECT']= 'practice'
os.environ['GOOGLE_API_KEY']= os.getenv('GEMINI_API_KEY')

app=FastAPI(title="Langchain Server", version='1.0.0', description="A simple practice API server used for testing langchain", )

model=GoogleGenerativeAI(model='gemini-2.0-flash')
llm=OllamaLLM(model='granite3-dense:2b')

joke_prompt=ChatPromptTemplate.from_template("Tell me a funny thing regarding the {topic}.")
interesting_prompt=ChatPromptTemplate.from_template("Tell me an interesting thing about the {topic}.")

add_routes(app, ChatGoogleGenerativeAI(model='gemini-2.0-flash'), path='/gemini', enable_feedback_endpoint=False, enable_public_trace_link_endpoint=False, playground_type='default')
add_routes(app, joke_prompt|model, path='/joke', enable_feedback_endpoint=False, enable_public_trace_link_endpoint=False, playground_type='default')
add_routes(app, interesting_prompt|llm, path='/interesting', enable_feedback_endpoint=False, enable_public_trace_link_endpoint=False, playground_type='default')


if __name__=='__main__':
  uvicorn.run(app=app, host="localhost", port=8000)
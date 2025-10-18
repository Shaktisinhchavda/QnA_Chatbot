import streamlit as st
import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
GEM_API = os.getenv("GEM_API")
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=GEM_API)

prompt = ChatPromptTemplate.from_messages(
    [
        ('system','youre a helpfull assistant. please help the users with their querries. '),
        ('user',"question:{question}")
    ]
)

def get_response(question, api_key=None, model=None, max_tokens=None, temperature=None):
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=GEM_API)
    output_parser = StrOutputParser()
    chain = prompt|llm|output_parser
    answer = chain.invoke({"question": question})
    return answer

st.title("Q&A with Gemini")
st.sidebar.title("Settings")
api_key=st.sidebar.text_input("API Key:",type="password")
llm = st.sidebar.selectbox("Model:",["gemini-2.0-flash","gemini-2.5-flash","gemini-1.0"])
temperature=st.sidebar.slider("Temperature:",0.0,1.0,0.7,0.1)
max_tokens=st.sidebar.slider("Max Tokens:",100,500,300,50)
st.write("Ask me anythhing)")
user_input = st.text_input("Your Question:")
if user_input:
    response = get_response(user_input, api_key=api_key, model=llm, max_tokens=max_tokens, temperature=temperature)
    st.write("Answer:")
    st.write(response)
else:
    st.write("Please enter a question to get started.")


import os
import requests
import streamlit as st
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
HF_API_KEY = os.getenv("OPENAI_API_KEY")  # tumne yahi naam rakha tha

# Hugging Face Inference Endpoint
API_URL = "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill"
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

def query(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    try:
        return response.json()
    except:
        return {"error": "Invalid response"}

# Streamlit UI
st.set_page_config(page_title="Interview Simulator", layout="wide")

st.title("💼 AI Interview Simulator")

st.sidebar.header("Interview Setup")
role = st.sidebar.selectbox("Select Job Role", ["Software Engineer", "Product Manager", "Data Analyst"])
domain = st.sidebar.text_input("Optional Domain (e.g., frontend, backend, ML, system design)")
mode = st.sidebar.radio("Select Interview Mode", ["Technical", "Behavioral"])

if st.sidebar.button("Start Interview"):
    st.session_state["chat"] = []

if "chat" not in st.session_state:
    st.session_state["chat"] = []

# Chat UI
for msg in st.session_state["chat"]:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Your Answer:")
if prompt:
    st.session_state["chat"].append({"role": "user", "content": prompt})

    # Send to Hugging Face
    output = query({"inputs": prompt})

    if "generated_text" in output:
        answer = output["generated_text"]
    elif isinstance(output, list) and len(output) > 0 and "generated_text" in output[0]:
        answer = output[0]["generated_text"]
    else:
        answer = "⚠️ Sorry, the model did not return a valid response."

    st.session_state["chat"].append({"role": "assistant", "content": answer})
    st.chat_message("assistant").write(answer)


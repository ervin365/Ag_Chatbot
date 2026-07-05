import streamlit as st
from rag_pipeline import RAGPipeline
from data_loader import load_txt
import time

st.set_page_config(page_title="RAG Chatbot", layout="wide")

st.title("📚 RAG-Based Intelligent Chatbot")

@st.cache_resource
def load_pipeline():
    pipeline = RAGPipeline()
    pipeline.build_knowledge_base("data/sample_docs.txt")
    return pipeline

pipeline = load_pipeline()

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("Ask a question:")

def stream_text(text):
    placeholder = st.empty()
    output = ""
    for char in text:
        output += char
        time.sleep(0.01)
        placeholder.markdown(output)

if user_input:
    response = pipeline.generate_answer(user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Bot", response))

    for role, msg in st.session_state.messages:
        st.write(f"**{role}:** {msg}")

    st.markdown("### 🤖 Response (streaming effect)")
    stream_text(response)

#
# import streamlit as st
# from rag_pipeline import RAGPipeline
# import os
# import time
#
# st.set_page_config(page_title="RAG Chatbot", layout="wide")
#
# st.title("📚 RAG-Based Intelligent Chatbot")
#
# DATA_DIR = "data"
#
# # Ensure data directory exists
# os.makedirs(DATA_DIR, exist_ok=True)
#
# # -----------------------------
# # Load pipeline
# # -----------------------------
# @st.cache_resource
# def load_pipeline():
#     return RAGPipeline()
#
# pipeline = load_pipeline()
#
# # -----------------------------
# # File Upload
# # -----------------------------
# st.sidebar.header("📂 Upload Knowledge Base File")
#
# uploaded_file = st.sidebar.file_uploader("Upload a .txt file", type=["txt"])
#
# if uploaded_file is not None:
#     file_path = os.path.join(DATA_DIR, uploaded_file.name)
#
#     # Save file to data directory
#     with open(file_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())
#
#     st.sidebar.success(f"File saved to {file_path}")
#
#     # Rebuild knowledge base from saved file
#     pipeline.build_knowledge_base(file_path)
#
#     st.sidebar.success("Knowledge base updated!")
#
# # -----------------------------
# # Session memory
# # -----------------------------
# if "messages" not in st.session_state:
#     st.session_state.messages = []
#
# # -----------------------------
# # Input
# # -----------------------------
# user_input = st.text_input("Ask a question:")
#
# # -----------------------------
# # Streaming effect
# # -----------------------------
# def stream_text(text):
#     placeholder = st.empty()
#     output = ""
#     for char in text:
#         output += char
#         time.sleep(0.01)
#         placeholder.markdown(output)
#
# # -----------------------------
# # Chat logic
# # -----------------------------
# if user_input:
#     response = pipeline.generate_answer(user_input)
#
#     st.session_state.messages.append(("You", user_input))
#     st.session_state.messages.append(("Bot", response))
#
#     for role, msg in st.session_state.messages:
#         st.write(f"**{role}:** {msg}")
#
#     st.markdown("### 🤖 Response (streaming effect)")
#     stream_text(response)
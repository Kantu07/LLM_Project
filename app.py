import streamlit as st
import groq as Groq

st.set_page_config(page_title = "kant's_llm" , layout = "centered")

st.title("AI Interview Assistant")

st.caption("Launched by Kantu")

st.caption("This application generates Questions & Answes foe interviews")

role = st.selectbox("Job role" , ["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engeneering","Network Engeneering"])

role = st.selectbox("Difficulty" , ["Trainee","Biggenner","Intermediate","Advanced"])

model = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-safeguard-20b"])

key = st.secrets['GROQ_API_KEY']


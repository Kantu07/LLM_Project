import streamlit as st
from groq import Groq

st.set_page_config(page_title = "kant's_llm" , layout = "centered")

st.title("AI Interview Assistant")

st.caption("Launched by Kantu")

st.caption("This application generates Questions & Answes foe interviews")

role = st.selectbox("Job role" , ["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engeneering","Network Engeneering"])

difficulty = st.selectbox("Difficulty" , ["Trainee","Biggenner","Intermediate","Advanced"])

mymodel = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-safeguard-20b","whisper-large-v3"])

key = st.secrets['GROQ_API_KEY']

prompt = "Give 5 Frquently asked Interview Questions with Answers for the jobrole" + role + " with " + difficulty + "difficulty level"

client = Groq(api_key = key)

if st.button("Generate"):
  response = client.chat.completion.create(
    model = mymodel,
    messages = [
      {
        "role" : "user",
        "content" : prompt
      }],
    temprature = 0.3,
  )
    st.write(response.choice[0].message.content)
  

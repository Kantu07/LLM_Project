import streamlit as st

from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")

st.title("AI Interview Assistant")

st.sidebar.title("AI Interview Assistant")

st.sidebar.header("Student Profile")
name = st.sidebar.text_input("Enter Name")
usn = st.sidebar.text_input("Enter USN")
semester = st.sidebar.selectbox("Semester", [1, 2, 3, 4, 5, 6, 7, 8])
year = st.sidebar.selectbox("Year", [1, 2, 3, 4])
cgpa = st.sidebar.number_input("Enter CGPA", min_value=0.0, max_value=10.0, step=0.1)
internship = st.sidebar.number_input("Internship Duration (Months)", min_value=0, max_value=24, step=1)
hobbies = st.sidebar.text_input("Your Hobbies")
interests = st.sidebar.text_input("Your Interests")
achievements = st.sidebar.text_area("Your Achievements")
work_mode = st.sidebar.selectbox("Preferred Work Mode", ["Work from Home", "Hybrid", "Office"])
st.sidebar.info("Generating interview questions! Get to know your ability where you are in the current possition Where you should be in CURRENT time")

st.caption("Launched by Kantesh")

st.caption("This application generates Questions and answers for interviews")

role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","software engineer","DevOps Engineer","Network Engineer"])

difficulty = st.selectbox("difficulty",["begineer","intermediate","advanced"])

mymodel = st.selectbox("Model", ["openai/gpt-oss-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b"])

nq= st.slider("Select value", 1, 10,1)

key = st.secrets['GROQ_API_KEY']

prompt = "Give" + str(nq) + "Frequently asked interview questions with answers for the job role"  + role + " with " + difficulty + "difficulty level"

client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
    model = mymodel,
    messages = [
      {
        "role" : "system",
        "content" : "you are an expert and experienced technical interviewer"
      },
      {
        "role" : "user",
        "content" : prompt
      } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
  st.caption("powered by github and streamlit")

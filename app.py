
import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

st.title("AI interview Assistant")
st.sidebar.title("Menu")

page = st.sidebar.radio("Select", ["Page Info", "Profile"])

if page == "Page Info":
    st.sidebar.write("AI Interview Assistant")
    st.sidebar.write("Generates interview questions and answers based on job role and difficulty.")

else:
    st.sidebar.write("Name: Arbiya Banu")
    st.sidebar.write("USN: 1SV24AI005")
    st.sidebar.write("Branch: AI & ML")
    st.sidebar.write("Semester: 5th")
    st.sidebar.write("SGPA:")
    st.sidebar.write("1st: 8.57 | 2nd: 7.90")
    st.sidebar.write("3rd: 8.67 | 4th: 8.79")
    
st.caption("Launched by Arbiya")
st.caption("This application generates questions and answer for interview")

role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])

difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])

model = st.selectbox("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b"])

questions = st.slider("Number of Interview Questions", 1, 10, 5)

key = st.secrets["GROQ_API_KEY"].strip()

prompt = "Give " + str(questions) + " Frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level"

client = Groq(api_key=key)

if st.button("Generate"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced Technical interviewer"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    st.write(response.choices[0].message.content)

st.caption("Powered by Github and Streamlit")

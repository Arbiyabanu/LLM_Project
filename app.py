
import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

st.title("AI interview Assistant")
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

import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

st.title("AI Interview Assistant")
st.caption("Launched by Arbiya")
st.caption("This application generates questions and answers for interviews")

role = st.selectbox(
    "Job role",
    ["Python Developer", "ML Developer", "Data Analyst",
     "Software Engineer", "Network Engineer"]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

model = st.selectbox(
    "Model",
    ["qwen/qwen3.8-27b", "openai/gpt-oss-120b",
     "openai/gpt-oss-20b"]
)

key = st.secrets["GROQ_API_KEY"]

prompt = (
    "Give 5 frequently asked questions with answers for the job role "
    + role + " with " + difficulty + " difficulty level."
)

client = Groq(api_key=key)

if st.button("Generate"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert and experienced technical interviewer."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    st.write(response.choices[0].message.content)

st.caption("Powered by GitHub and Streamlit")

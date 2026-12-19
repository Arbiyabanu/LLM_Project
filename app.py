
import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")

st.title("AI interview Assistant")
st.sidebar.title("Menu")

page = st.sidebar.radio("Select", ["Page Info", "Profile"])

if page == "Page Info":
    st.sidebar.subheader("About Project")
    st.sidebar.write("""
    **AI Interview Assistant**

    This application helps students prepare for technical interviews.

    **Features:**
    - Select different job roles.
    - Choose difficulty level.
    - Select AI model.
    - Generate 1 to 10 interview questions.
    - Get questions with answers.

    **Technology Used:**
    - Python
    - Streamlit
    - Groq API
    - LLM

    **Objective:**
    To make interview preparation easy
    and improve technical knowledge.
    """)

else:
    st.sidebar.subheader("My Profile")
    st.sidebar.write("""
    **Name:** Arbiya Banu

    **USN:** 1SV24AI005

    **Branch:** AI & ML

    **Semester:** 5th Semester

    **College:** Shridevi Institute of Engineering and Technology

    **Academic Details:**
    - 1st Sem: 8.57
    - 2nd Sem: 7.90
    - 3rd Sem: 8.67
    - 4th Sem: 8.79

    **Skills:**
    - Python
    - C Programming
    - Machine Learning
    - Data Structures

    **Interests:**
    - Reading books
    - Travelling

    **Career Goal:**
    To become an AI Engineer.
    """)
    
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

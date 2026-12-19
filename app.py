import streamlit as st
import groq as Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI interview Assistant")
st.caption("Launched by Arbiya")
st.caption("This application generates questions and answer for interview")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])

from groq import Groq
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

try:
    api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    api_key = None

if not api_key:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env or secrets.toml file.")

client = Groq(api_key=api_key)

def recommend_courses(
    resume_text,
    missing_skills,
    job_description
):

    prompt = f"""
    You are an expert career mentor.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Missing Skills:
    {', '.join(missing_skills)}

    Analyze the candidate and provide:

    1. Recommended Courses
    2. Recommended Certifications
    3. Project Ideas
    4. Learning Roadmap
    5. Interview Preparation Topics

    Format nicely using headings and bullet points.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are an expert career mentor."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
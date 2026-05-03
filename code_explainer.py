import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Code Explainer", layout="wide")

st.title("AI Code Explainer Tool")

language = st.selectbox(
    "Programming Language",
    ["Python", "Java", "JavaScript", "C++", "Other"]
)

mode = st.selectbox(
    "Explanation Mode",
    ["Beginner", "Advanced"]
)

bug_detection = st.checkbox("Enable Bug Detection")

code_input = st.text_area("Paste your code here", height=300)

def build_prompt(code, lang, mode, bug):
    if mode == "Beginner":
        level_instruction = "Explain the code in very simple terms step by step as if teaching a beginner."
    else:
        level_instruction = "Provide a detailed technical explanation of the code including logic, structure, and optimizations."

    bug_instruction = ""
    if bug:
        bug_instruction = "Also identify any bugs, issues, or improvements in the code."

    prompt = f"""
    You are an expert {lang} developer.

    {level_instruction}

    {bug_instruction}

    Code:
    {code}
    """

    return prompt

if st.button("Explain Code"):
    if code_input.strip() == "":
        st.warning("Please enter code")
    else:
        prompt = build_prompt(code_input, language, mode, bug_detection)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        explanation = response.choices[0].message.content

        st.subheader("Explanation")
        st.write(explanation)
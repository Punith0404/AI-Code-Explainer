# AI-Code-Explainer

## Project Overview

This project is a web-based AI code explainer that helps users understand programming code by generating clear, natural language explanations.
Users can input code snippets, and the application provides a detailed explanation of how the code works.

---

## Tech Stack

* Python
* Streamlit
* Groq API
* python-dotenv

---

## Problem Statement

Understanding unfamiliar code can be difficult, especially for beginners.
This project simplifies code comprehension by converting complex code into easy-to-understand explanations, helping users learn faster and debug more effectively.

---

## How to Run

### Clone the repository

```bash id="n2k8vx"
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### Install dependencies

```bash id="b7q4mt"
pip install -r requirements.txt
```

### Set up environment variables

Create a `.env` file in the root directory and add:

```bash id="h5z9wp"
GROQ_API_KEY=your_api_key_here
```

### Run the application

```bash id="c3m1rq"
streamlit run app.py
```

The application will open in your browser.

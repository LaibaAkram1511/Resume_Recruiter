# AI Resume Recruiter Assistant

An AI-powered Resume Analyzer built using Streamlit and Groq LLM.

## Features

- Upload PDF Resume
- Upload DOCX Resume
- Optional Target Role
- Resume Score
- ATS Score
- Role Match
- Missing Skills
- Missing ATS Keywords
- Resume Section Review
- Interview Readiness
- AI Suggestions

## Tech Stack

- Streamlit
- Groq API
- Llama 3.3 70B
- PyMuPDF
- python-docx

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

Run

```bash
python -m streamlit run app.py
```
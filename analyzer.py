import os
from groq import Groq
from dotenv import load_dotenv
from prompts import GENERAL_PROMPT, ROLE_PROMPT

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_resume(resume_text: str, role: str = "") -> str:
    """
    Analyze resume using Groq LLM.
    If role is provided, evaluate against that role.
    """

    if role.strip():

        prompt = ROLE_PROMPT.format(
            role=role,
            resume=resume_text
        )

    else:

        prompt = GENERAL_PROMPT.format(
            resume=resume_text
        )

    try:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a senior Technical Recruiter, ATS Expert, "
                        "Career Coach, and Resume Reviewer."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3,
            max_tokens=1800,
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"""
# ❌ Error

Unable to analyze the resume.

**Reason**
{e}
Please check:

- Groq API Key
- Internet connection
- Model availability
"""
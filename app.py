import streamlit as st
from analyzer import analyze_resume
from utils import extract_text

st.set_page_config(
    page_title="AI Resume Recruiter",
    page_icon="📄",
    layout="wide"
)

# -------------------- Custom CSS --------------------

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#4F46E5;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:20px;
}

.metric-box{
    background:#f5f7ff;
    padding:18px;
    border-radius:12px;
    border:1px solid #d9e2ff;
}

.result-box{
    background:#ffffff;
    padding:20px;
    border-radius:12px;
    border:1px solid #dcdcdc;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- Header --------------------

st.markdown('<p class="main-title">📄 AI Resume Recruiter Assistant</p>', unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">Analyze resumes using Groq LLM and receive ATS-friendly improvement suggestions.</p>',
    unsafe_allow_html=True
)

# -------------------- Sidebar --------------------

with st.sidebar:

    st.header("⚙ Settings")

    role = st.text_input(
        "🎯 Target Role (Optional)",
        placeholder="AI Engineer"
    )

    st.markdown("---")

    st.info(
        """
Upload your resume in **PDF** or **DOCX** format.

If a role is provided, the AI will evaluate your resume specifically for that role.
"""
    )

# -------------------- Upload --------------------

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

# -------------------- Analyze --------------------

if uploaded_file:

    resume_text = extract_text(uploaded_file)

    st.success("Resume uploaded successfully!")

    with st.expander("📄 Resume Preview"):

        st.write(resume_text[:3500])

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🚀 Analyze Resume", use_container_width=True):

        with st.spinner("Analyzing resume using AI..."):

            result = analyze_resume(
                resume_text=resume_text,
                role=role
            )

        st.success("Analysis Complete!")

        st.markdown("---")

        st.markdown("## 📊 AI Analysis")

        st.markdown(result)

# -------------------- Empty Screen --------------------

else:

    st.markdown("## ✨ Features")

    col1, col2 = st.columns(2)

    with col1:

        st.info("""
### ✔ Resume Score

Get an overall ATS score for your resume.
""")

        st.info("""
### ✔ Strengths

Identify what's already working well.
""")

        st.info("""
### ✔ Weaknesses

Find missing sections and weak areas.
""")

    with col2:

        st.info("""
### ✔ ATS Keywords

Discover missing keywords recruiters look for.
""")

        st.info("""
### ✔ Role Matching

Match your resume against a target job role.
""")

        st.info("""
### ✔ Improvement Suggestions

Receive AI-generated recommendations to improve your resume.
""")

st.markdown("---")

st.markdown(
    '<p class="footer">Built with ❤️ using Streamlit + Groq LLM</p>',
    unsafe_allow_html=True
)
import streamlit as st
import requests
import os


# ---------------- CONFIG ----------------
BACKEND_URL = "http://127.0.0.1:8001/api/analyze-resume"
DOWNLOAD_URL = "http://127.0.0.1:8001/api/download"

st.set_page_config(
    page_title="AI Resume Optimizer",
    layout="wide",
    page_icon="🧠",
)

# ---------------- STYLES ----------------
if os.path.exists("style.css"):
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<h1 style='text-align:center;'>🚀 Transform Your Resume with AI</h1>
<p style='text-align:center; font-size:18px; color:gray;'>
Get ATS optimization, keyword matching, and personalized recommendations in seconds
</p>
""", unsafe_allow_html=True)

st.markdown("### 📂 Upload Documents")
st.caption("Upload your **resume** and **job description** (PDF or Word format).")

col1, col2 = st.columns(2)
with col1:
    resume_file = st.file_uploader("📄 Your Resume", type=["pdf", "docx"], key="resume")
with col2:
    jd_file = st.file_uploader("🧾 Job Description", type=["pdf", "docx"], key="jd")

st.markdown("---")

# ✍️ Text-based JD fallback
jd_text = None
if not jd_file:
    st.markdown("#### ✍️ Or paste your Job Description below:")
    jd_text = st.text_area("Job Description (if not uploaded)", height=200, key="jd_text")

# ---------------- SUBMIT ----------------
if st.button("Analyze Resume", use_container_width=True, type="primary"):
    if not resume_file:
        st.error("Please upload your resume first.")
    elif not (jd_file or jd_text):
        st.error("Please upload or paste a job description.")
    else:
        with st.spinner("🔍 Analyzing your resume with AI... please wait ⏳"):
            files = {"resume": (resume_file.name, resume_file, resume_file.type)}
            data = {}

            if jd_file:
                files["jd"] = (jd_file.name, jd_file, jd_file.type)
            elif jd_text:
                data["jd_text"] = jd_text

            try:
                response = requests.post(BACKEND_URL, files=files, data=data)
                if response.status_code == 200:
                    result = response.json()
                    st.session_state["result"] = result
                    st.success("✅ Analysis complete!")
                else:
                    st.error(f"❌ Backend error: {response.text}")
            except Exception as e:
                st.error(f"⚠️ Backend connection failed: {str(e)}")

# ---------------- DISPLAY RESULTS ----------------
if "result" in st.session_state:
    result = st.session_state["result"]

    st.markdown("## 📊 Resume Analysis Report")
    c1, c2, c3 = st.columns(3)
    c1.metric("ATS Score", f"{result.get('ats_score', 0)}/100")
    c2.metric("Job Relevance", f"{result.get('relevance_score', 0)}/100")
    c3.metric("Readability", f"{result.get('readability_score', 0)}/100")

    st.markdown("---")
    st.markdown("### 🧠 Keyword Analysis")
    st.markdown("**✅ Covered Keywords**")
    covered_html = " ".join([f"<span class='chip-green'>{kw}</span>" for kw in result.get("covered_keywords", [])])
    st.write(covered_html, unsafe_allow_html=True)

    st.markdown("**❌ Missing Keywords**")
    missing_html = " ".join([f"<span class='chip-red'>{kw}</span>" for kw in result.get("missing_keywords", [])])
    st.write(missing_html, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📝 Optimized Resume Preview")
    st.text_area("Optimized Resume Content", result.get("optimized_content", ""), height=300)

    st.markdown("---")
    st.markdown("### Cover Letter")
    st.text_area("Generated Cover Letter", result.get("cover_letter", ""), height=250)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.download_button(
            "📄 Download Optimized Resume (Text)",
            result.get("optimized_content", ""),
            file_name="optimized_resume.txt"
        )
    with col2:
        st.download_button(
            "Download Cover Letter",
            result.get("cover_letter", ""),
            file_name="cover_letter.txt"
        )
    with col3:
        file_name = result.get("file_download", "tailored_resume.docx")
        download_url = f"{DOWNLOAD_URL}/{file_name}"
        st.markdown(f"[🧾 Download Tailored Resume (.docx)]({download_url})", unsafe_allow_html=True)

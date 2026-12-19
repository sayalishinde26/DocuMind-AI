
import streamlit as st

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #eef2ff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #11182b, #0b1020);
    border-right: 1px solid #252d45;
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

.hero {
    padding: 35px;
    border-radius: 24px;
    background: linear-gradient(135deg, #5b4bdb, #2864d8, #142b55);
    border: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 40px;
    font-weight: 800;
    color: white;
    margin-bottom: 10px;
}

.hero p {
    font-size: 16px;
    color: #e0e7ff;
}

.card {
    background: linear-gradient(145deg, #171f34, #12192a);
    border: 1px solid #29334b;
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 15px;
}

.card h3 {
    color: #f3f4f6;
}

.card p {
    color: #aab6d0;
}

.feature-icon {
    font-size: 35px;
    margin-bottom: 10px;
}

.small-label {
    color: #a5b4fc;
    font-size: 13px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

div.stButton > button {
    border-radius: 12px;
    background: linear-gradient(90deg, #6757e8, #3877f5);
    color: white;
    border: none;
    height: 48px;
    font-weight: 600;
    transition: 0.2s;
}

div.stButton > button:hover {
    border: 1px solid #8c9eff;
    transform: translateY(-2px);
    color: white;
}

div[data-testid="stFileUploader"] {
    background: #141d31;
    border: 1px dashed #465477;
    border-radius: 16px;
    padding: 10px;
}

div[data-testid="stMetric"] {
    background: #151e32;
    border: 1px solid #293550;
    padding: 18px;
    border-radius: 16px;
}

h1, h2, h3 {
    color: #f8fafc;
}

.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

hr {
    border-color: #29334b;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("# 🎓 DocuMind AI")
    st.caption("Your AI-powered study companion")
    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "💬 PDF Chat",
            "🎯 Exam Prep AI"
        ]
    )

    st.markdown("---")
    st.markdown("### ✨ Your Study Space")
    st.caption("Learn smarter. Prepare faster. Score better.")

    st.markdown("---")
    st.caption("Powered by AI • DocuMind AI")


# ---------------- DASHBOARD ----------------
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="small-label">YOUR PERSONAL AI STUDY ASSISTANT</div>
        <h1>Study smarter, not harder. 🚀</h1>
        <p>Upload documents, understand difficult concepts,
        prepare for exams and turn your study material into knowledge.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Explore your workspace")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="feature-icon">💬</div>
            <h3>PDF Chat</h3>
            <p>Upload your notes, textbooks or PDFs.
            Ask questions and get answers directly from your documents.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open PDF Chat →", use_container_width=True):
            st.session_state["page"] = "💬 PDF Chat"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="card">
            <div class="feature-icon">🎯</div>
            <h3>Exam Prep AI</h3>
            <p>Analyze previous-year papers, discover repeated questions
            and generate exam-ready answers.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Exam Prep AI →", use_container_width=True):
            st.session_state["page"] = "🎯 Exam Prep AI"
            st.rerun()

    st.markdown("## Why DocuMind AI?")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="card">
        <div class="feature-icon">⚡</div>
        <h3>Save Time</h3>
        <p>Spend less time searching and more time learning.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="card">
        <div class="feature-icon">🧠</div>
        <h3>AI-Powered Learning</h3>
        <p>Understand topics with clear, simple explanations.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="card">
        <div class="feature-icon">🎓</div>
        <h3>Exam Ready</h3>
        <p>Practice smarter using your study materials.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- PDF CHAT ----------------
elif page == "💬 PDF Chat":

    st.markdown("""
    <div class="hero">
        <div class="small-label">DOCUMENT INTELLIGENCE</div>
        <h1>Chat with your documents 💬</h1>
        <p>Upload your PDF and let AI help you understand it.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>📂 Upload your study material</h3>
    <p>Upload a textbook, notes, assignments or any PDF document.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose your PDF file",
        type=["pdf"],
        key="pdf_chat_upload"
    )

    if uploaded_file:
        st.success(f"📄 Uploaded: {uploaded_file.name}")

        st.markdown("### Ask your document")

        question = st.text_input(
            "Your question",
            placeholder="Explain this topic in simple words..."
        )

        if st.button("✨ Generate Answer", use_container_width=True):
            if question.strip():
                st.info("Your PDF Chat AI will be connected in the next development step.")
            else:
                st.warning("Please enter a question first.")


# ---------------- EXAM PREP AI ----------------
elif page == "🎯 Exam Prep AI":

    st.markdown("""
    <div class="hero">
        <div class="small-label">SMART EXAM PREPARATION</div>
        <h1>Your exams. Your strategy. Your success. 🎯</h1>
        <p>Analyze previous-year question papers and prepare
        for your university exams with AI.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📚 Tell us about your examination")

    col1, col2 = st.columns(2)

    with col1:
        university = st.text_input(
            "🏛️ University",
            placeholder="Enter your university name"
        )

        course = st.selectbox(
            "🎓 Course",
            ["Select Course", "B.E.", "B.Tech.", "B.Sc.",
             "BCA", "BBA", "MCA", "M.Tech.", "Other"]
        )

        branch = st.text_input(
            "💻 Branch / Specialization",
            placeholder="Computer Engineering"
        )

    with col2:
        semester = st.selectbox(
            "📅 Semester",
            ["Select Semester", "Semester 1", "Semester 2",
             "Semester 3", "Semester 4", "Semester 5",
             "Semester 6", "Semester 7", "Semester 8"]
        )

        subject = st.text_input(
            "📖 Subject",
            placeholder="Database Management Systems"
        )

        exam_type = st.selectbox(
            "📝 Examination",
            ["Regular Exam", "Supplementary Exam", "Internal Exam"]
        )

    st.markdown("---")

    st.markdown("""
    <div class="card">
    <h3>📄 Upload Previous Year Question Papers</h3>
    <p>Upload multiple papers to discover repeated questions,
    important topics and exam patterns.</p>
    </div>
    """, unsafe_allow_html=True)

    papers = st.file_uploader(
        "Upload question papers in PDF format",
        type=["pdf"],
        accept_multiple_files=True,
        key="exam_papers"
    )

    if papers:
        st.success(f"✅ {len(papers)} question paper(s) uploaded")

        for paper in papers:
            st.write("📄", paper.name)

    st.markdown("---")

    st.markdown("### ✨ What do you want AI to do?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>🔁 Repeated Questions</h3>
        <p>Identify questions repeated across multiple years.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>⭐ Important Questions</h3>
        <p>Identify important questions and frequently covered topics.</p>
        </div>
        """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="card">
        <h3>✍️ AI Answers</h3>
        <p>Generate answers in simple, exam-oriented language.</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="card">
        <h3>📑 Revision Notes</h3>
        <p>Create quick revision notes for your examination.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("")

    if st.button("🚀 Analyze My Question Papers", use_container_width=True):

        if not university:
            st.warning("Please enter your university name.")
        elif not subject:
            st.warning("Please enter your subject name.")
        elif not papers:
            st.warning("Please upload at least one question paper PDF.")
        else:
            st.info("🎯 Exam Prep AI analysis engine will be connected in the next step.")

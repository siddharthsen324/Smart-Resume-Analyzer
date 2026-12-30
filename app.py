import streamlit as st
import PyPDF2

# 1. Skill database

skills_db = {

    # 💻 Software / Dev
    "java developer": ["java", "spring", "hibernate", "sql", "rest api", "microservices"],
    "python developer": ["python", "django", "flask", "api", "pandas", "oop"],
    "web developer": ["html", "css", "javascript", "react", "node", "api"],
    "frontend developer": ["html", "css", "javascript", "react", "tailwind", "ui"],
    "backend developer": ["node", "express", "database", "api", "authentication"],
    "full stack developer": ["html", "css", "javascript", "react", "node", "mongodb"],

    # 📊 Data / AI
    "data analyst": ["python", "pandas", "excel", "sql", "data visualization"],
    "data scientist": ["python", "pandas", "numpy", "machine learning", "statistics"],
    "machine learning engineer": ["python", "ml", "tensorflow", "pytorch", "scikit-learn"],
    "ai engineer": ["python", "nlp", "deep learning", "transformers", "llm"],

    # ☁️ Cloud / DevOps
    "devops engineer": ["docker", "kubernetes", "ci/cd", "aws", "linux"],
    "cloud engineer": ["aws", "azure", "gcp", "networking", "security"],

    # 🛢️ Database
    "database administrator": ["sql", "mysql", "postgresql", "backup", "performance tuning"],

    # 🔐 Security
    "cybersecurity analyst": ["network security", "firewalls", "ethical hacking", "siem"],

    # 📱 Mobile
    "android developer": ["java", "kotlin", "android sdk", "ui", "firebase"],
    "ios developer": ["swift", "ios", "xcode", "ui", "api"],

    # 🎨 Design
    "ui ux designer": ["figma", "wireframe", "prototype", "user research", "design"],

    # 🧪 Testing
    "qa engineer": ["testing", "automation", "selenium", "bug tracking"],

    # 🧾 Business / Non-tech
    "business analyst": ["excel", "communication", "data analysis", "reporting"],
    "product manager": ["strategy", "roadmap", "agile", "communication"],
    "digital marketer": ["seo", "content", "social media", "analytics"],

    # 🧑‍💼 Fresher / Generic
    "software engineer": ["java", "python", "dsa", "problem solving"],
    "intern": ["basic programming", "learning", "teamwork"]
}


# 2. Extract text from PDF
def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text().lower()
    return text

# 3. Analyze Function
def analyze(text, role):
    role = role.lower()
    if role not in skills_db:
        return None

    required_skills = skills_db[role]
    found = []
    missing = []

    for skill in required_skills:
        if skill in text:
            found.append(skill)
        else:
            missing.append(skill)

    score = int((len(found) / len(required_skills)) * 100)
    return score, found, missing

# 4. UI Setup
st.set_page_config(page_title="Resume Analyzer", page_icon="📄")

# Custom CSS for better styling
st.markdown("""
<style>
    .main { background-color: #0E1117; color: white; }
    .stProgress > div > div > div > div { background-color: #4CAF50; }
</style>
""", unsafe_allow_html=True)

st.title("🚀 Smart Resume Analyzer")
st.markdown("### 📄 Upload your resume and analyze your job fit")

role = st.text_input("💼 Enter Job Role (e.g. java developer)")
file = st.file_uploader("📂 Upload Resume (PDF)", type=["pdf"])

if file and role:
    text = extract_text(file)
    result = analyze(text, role)

    if result:
        score, found, missing = result

        # Match Score Section
        st.markdown(f"## 🎯 Match Score: {score}%")
        st.progress(score / 100)

        # Columns for Skills
        col1, col2 = st.columns(2)

        with col1:
            st.success("✅ Found Skills")
            if found:
                for skill in found:
                    st.markdown(f"- **{skill.title()}**")
            else:
                st.write("None")

        with col2:
            st.error("❌ Missing Skills")
            if missing:
                for skill in missing:
                    st.markdown(f"- {skill.title()}")
            else:
                st.write("None")

        # Final Verdict
        st.divider()
        if score > 70:
            st.balloons()
            st.success("🔥 **Strong Profile!** You are a great match for this role.")
        else:
            st.warning("⚠️ **Improve your resume.** Try adding the missing skills to increase your score.")
    else:
        st.error("❌ Role not supported in our database.")  
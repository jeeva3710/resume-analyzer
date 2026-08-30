import re
import streamlit as st
from pypdf import PdfReader


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="AI Resume & Career Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume & Career Analyzer")
st.write(
    "Upload your resume, select a target job role, and analyze your "
    "current suitability, missing skills, learning requirements, "
    "and alternative career options."
)


# ---------------------------------------------------------
# JOB ROLE DATABASE
# ---------------------------------------------------------
JOB_ROLES = {

    "Data Analyst": {
        "skills": [
            "python",
            "sql",
            "excel",
            "power bi",
            "tableau",
            "pandas",
            "numpy",
            "statistics"
        ],
        "tools": [
            "power bi",
            "tableau",
            "excel",
            "mysql"
        ],
        "knowledge": [
            "data analysis",
            "statistics",
            "data visualization",
            "data cleaning"
        ],
        "projects": [
            "dashboard",
            "analysis",
            "visualization"
        ],
        "certifications": [
            "power bi",
            "data analytics",
            "tableau"
        ]
    },

    "Data Scientist": {
        "skills": [
            "python",
            "sql",
            "pandas",
            "numpy",
            "scikit-learn",
            "machine learning",
            "statistics",
            "deep learning"
        ],
        "tools": [
            "jupyter",
            "tensorflow",
            "pytorch",
            "git"
        ],
        "knowledge": [
            "machine learning",
            "statistics",
            "data preprocessing",
            "feature engineering"
        ],
        "projects": [
            "prediction",
            "classification",
            "regression",
            "machine learning"
        ],
        "certifications": [
            "data science",
            "machine learning",
            "artificial intelligence"
        ]
    },

    "Machine Learning Engineer": {
        "skills": [
            "python",
            "machine learning",
            "scikit-learn",
            "tensorflow",
            "pytorch",
            "deep learning",
            "sql",
            "git"
        ],
        "tools": [
            "docker",
            "git",
            "github",
            "mlflow",
            "aws"
        ],
        "knowledge": [
            "machine learning",
            "deep learning",
            "model deployment",
            "mlops"
        ],
        "projects": [
            "machine learning",
            "prediction",
            "deployment",
            "classification"
        ],
        "certifications": [
            "machine learning",
            "deep learning",
            "aws"
        ]
    },

    "AI Engineer": {
        "skills": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "pytorch",
            "nlp",
            "computer vision",
            "artificial intelligence"
        ],
        "tools": [
            "git",
            "docker",
            "hugging face",
            "openai",
            "aws"
        ],
        "knowledge": [
            "artificial intelligence",
            "deep learning",
            "natural language processing",
            "computer vision"
        ],
        "projects": [
            "chatbot",
            "computer vision",
            "nlp",
            "artificial intelligence"
        ],
        "certifications": [
            "artificial intelligence",
            "deep learning",
            "machine learning"
        ]
    },

    "Python Developer": {
        "skills": [
            "python",
            "sql",
            "html",
            "css",
            "javascript",
            "flask",
            "django",
            "git"
        ],
        "tools": [
            "git",
            "github",
            "mysql",
            "postman"
        ],
        "knowledge": [
            "object oriented programming",
            "api",
            "database",
            "backend development"
        ],
        "projects": [
            "web application",
            "api",
            "python",
            "backend"
        ],
        "certifications": [
            "python",
            "web development"
        ]
    },

    "Full Stack Developer": {
        "skills": [
            "html",
            "css",
            "javascript",
            "react",
            "node.js",
            "python",
            "sql",
            "git"
        ],
        "tools": [
            "github",
            "mongodb",
            "mysql",
            "postman"
        ],
        "knowledge": [
            "frontend development",
            "backend development",
            "rest api",
            "database"
        ],
        "projects": [
            "web application",
            "website",
            "full stack"
        ],
        "certifications": [
            "web development",
            "full stack"
        ]
    },

    "Cyber Security Analyst": {
        "skills": [
            "network security",
            "cyber security",
            "linux",
            "python",
            "wireshark",
            "ethical hacking",
            "sql"
        ],
        "tools": [
            "wireshark",
            "nmap",
            "kali linux",
            "metasploit"
        ],
        "knowledge": [
            "network security",
            "cryptography",
            "vulnerability assessment",
            "security monitoring"
        ],
        "projects": [
            "security",
            "vulnerability",
            "network"
        ],
        "certifications": [
            "security+",
            "ceh",
            "cyber security"
        ]
    },

    "Cloud Engineer": {
        "skills": [
            "linux",
            "python",
            "networking",
            "docker",
            "aws",
            "azure",
            "git"
        ],
        "tools": [
            "aws",
            "azure",
            "docker",
            "github"
        ],
        "knowledge": [
            "cloud computing",
            "networking",
            "virtualization",
            "cloud deployment"
        ],
        "projects": [
            "cloud",
            "deployment",
            "hosting"
        ],
        "certifications": [
            "aws",
            "azure",
            "cloud"
        ]
    },

    "DevOps Engineer": {
        "skills": [
            "linux",
            "python",
            "git",
            "docker",
            "kubernetes",
            "jenkins",
            "aws"
        ],
        "tools": [
            "docker",
            "kubernetes",
            "jenkins",
            "github"
        ],
        "knowledge": [
            "ci/cd",
            "deployment",
            "automation",
            "cloud computing"
        ],
        "projects": [
            "deployment",
            "automation",
            "devops"
        ],
        "certifications": [
            "aws",
            "devops",
            "kubernetes"
        ]
    }
}


# ---------------------------------------------------------
# LEARNING RECOMMENDATIONS
# ---------------------------------------------------------
LEARNING_GUIDE = {

    "python": "Learn Python fundamentals, OOP, functions, file handling and libraries.",

    "sql": "Learn SQL queries, joins, subqueries, aggregation and database design.",

    "machine learning":
        "Learn supervised and unsupervised learning, model evaluation and feature engineering.",

    "deep learning":
        "Learn neural networks, CNNs, RNNs and deep-learning fundamentals.",

    "tensorflow":
        "Practice building and training neural networks using TensorFlow/Keras.",

    "pytorch":
        "Learn tensor operations, neural-network design and model training using PyTorch.",

    "scikit-learn":
        "Learn preprocessing, classification, regression, clustering and model evaluation.",

    "docker":
        "Learn Docker images, containers, Dockerfiles and application containerization.",

    "mlflow":
        "Learn experiment tracking, model versioning and ML lifecycle management.",

    "mlops":
        "Study model deployment, monitoring, pipelines, CI/CD and model versioning.",

    "aws":
        "Learn AWS fundamentals such as EC2, S3, IAM and cloud deployment.",

    "azure":
        "Learn Azure fundamentals, virtual machines, storage and application deployment.",

    "git":
        "Learn version control, commits, branches, merges and collaboration using Git.",

    "github":
        "Learn repositories, pull requests, issues, branches and GitHub Actions.",

    "react":
        "Learn components, props, state, hooks and frontend application development.",

    "node.js":
        "Learn server-side JavaScript, Express and REST API development.",

    "flask":
        "Learn Flask routing, forms, REST APIs and web application development.",

    "django":
        "Learn Django models, views, templates, authentication and REST APIs.",

    "power bi":
        "Learn data modelling, DAX, Power Query and interactive dashboard development.",

    "tableau":
        "Learn data visualization, dashboards, filters and calculated fields.",

    "statistics":
        "Study probability, hypothesis testing, distributions, correlation and regression.",

    "linux":
        "Learn Linux commands, permissions, processes, shell scripting and networking.",

    "kubernetes":
        "Learn pods, deployments, services, scaling and container orchestration.",

    "jenkins":
        "Learn CI/CD pipelines, automated builds, testing and deployment.",

    "network security":
        "Learn TCP/IP, firewalls, IDS/IPS, network attacks and security monitoring.",

    "ethical hacking":
        "Learn reconnaissance, vulnerability scanning, penetration testing and reporting.",

    "wireshark":
        "Practice packet capture, protocol analysis and network troubleshooting.",

    "nlp":
        "Learn text preprocessing, embeddings, transformers and language models.",

    "computer vision":
        "Learn image processing, CNNs, object detection and image classification."
}


# ---------------------------------------------------------
# PDF EXTRACTION
# ---------------------------------------------------------
def extract_text_from_pdf(uploaded_file):

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ---------------------------------------------------------
# CLEAN TEXT
# ---------------------------------------------------------
def clean_text(text):

    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    return text


# ---------------------------------------------------------
# CHECK TERM IN RESUME
# ---------------------------------------------------------
def contains_term(text, term):

    return term.lower() in text.lower()


# ---------------------------------------------------------
# FIND MATCHES
# ---------------------------------------------------------
def find_matches(resume_text, requirements):

    matched = []

    missing = []

    for requirement in requirements:

        if contains_term(resume_text, requirement):
            matched.append(requirement)

        else:
            missing.append(requirement)

    return matched, missing


# ---------------------------------------------------------
# CATEGORY SCORE
# ---------------------------------------------------------
def category_score(resume_text, requirements):

    if not requirements:
        return 0

    matched, _ = find_matches(
        resume_text,
        requirements
    )

    score = (
        len(matched)
        /
        len(requirements)
    ) * 100

    return round(score, 2)


# ---------------------------------------------------------
# ROLE SCORE
# ---------------------------------------------------------
def calculate_role_score(resume_text, role_data):

    skill_score = category_score(
        resume_text,
        role_data["skills"]
    )

    project_score = category_score(
        resume_text,
        role_data["projects"]
    )

    tool_score = category_score(
        resume_text,
        role_data["tools"]
    )

    knowledge_score = category_score(
        resume_text,
        role_data["knowledge"]
    )

    certification_score = category_score(
        resume_text,
        role_data["certifications"]
    )

    # Weighted scoring system

    total_score = (
        skill_score * 0.50
        +
        project_score * 0.20
        +
        tool_score * 0.15
        +
        knowledge_score * 0.10
        +
        certification_score * 0.05
    )

    return {

        "overall": round(total_score, 2),

        "skill": skill_score,

        "project": project_score,

        "tool": tool_score,

        "knowledge": knowledge_score,

        "certification": certification_score
    }


# ---------------------------------------------------------
# SUITABILITY LEVEL
# ---------------------------------------------------------
def get_suitability(score):

    if score >= 80:
        return "Strong Match"

    elif score >= 65:
        return "Suitable"

    elif score >= 50:
        return "Partially Suitable"

    else:
        return "Low Match"


# ---------------------------------------------------------
# ALTERNATIVE JOB RECOMMENDATIONS
# ---------------------------------------------------------
def recommend_alternative_roles(
    resume_text,
    selected_role
):

    recommendations = []

    for role, data in JOB_ROLES.items():

        score_data = calculate_role_score(
            resume_text,
            data
        )

        recommendations.append(
            (
                role,
                score_data["overall"]
            )
        )

    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return recommendations


# ---------------------------------------------------------
# USER INTERFACE
# ---------------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    uploaded_resume = st.file_uploader(
        "1. Upload Resume",
        type=["pdf"]
    )

with col2:

    selected_role = st.selectbox(
        "2. Select Target Job Role",
        list(JOB_ROLES.keys())
    )


analyze_button = st.button(
    "Analyze Resume",
    type="primary",
    use_container_width=True
)


# ---------------------------------------------------------
# ANALYSIS
# ---------------------------------------------------------
if analyze_button:

    if uploaded_resume is None:

        st.warning(
            "Please upload a resume before analysis."
        )

    else:

        with st.spinner(
            "Analyzing resume..."
        ):

            resume_text = extract_text_from_pdf(
                uploaded_resume
            )

            resume_text = clean_text(
                resume_text
            )

            role_data = JOB_ROLES[
                selected_role
            ]

            score_data = calculate_role_score(
                resume_text,
                role_data
            )

            overall_score = score_data[
                "overall"
            ]

            suitability = get_suitability(
                overall_score
            )


        # -------------------------------------------------
        # OVERALL RESULT
        # -------------------------------------------------

        st.divider()

        st.header(
            "📊 Resume Analysis Result"
        )

        metric1, metric2 = st.columns(2)

        with metric1:

            st.metric(
                "Target Role",
                selected_role
            )

        with metric2:

            st.metric(
                "Overall Suitability Score",
                f"{overall_score}%"
            )

        st.progress(
            min(
                overall_score / 100,
                1.0
            )
        )


        if overall_score >= 80:

            st.success(
                f"Suitability: {suitability}"
            )

        elif overall_score >= 65:

            st.success(
                f"Suitability: {suitability}"
            )

        elif overall_score >= 50:

            st.warning(
                f"Suitability: {suitability}"
            )

        else:

            st.error(
                f"Suitability: {suitability}"
            )


        # -------------------------------------------------
        # SCORE BREAKDOWN
        # -------------------------------------------------

        st.subheader(
            "Score Breakdown"
        )

        c1, c2, c3, c4, c5 = st.columns(5)

        c1.metric(
            "Skills",
            f"{score_data['skill']}%"
        )

        c2.metric(
            "Projects",
            f"{score_data['project']}%"
        )

        c3.metric(
            "Tools",
            f"{score_data['tool']}%"
        )

        c4.metric(
            "Knowledge",
            f"{score_data['knowledge']}%"
        )

        c5.metric(
            "Certifications",
            f"{score_data['certification']}%"
        )


        # -------------------------------------------------
        # SKILL MATCHING
        # -------------------------------------------------

        matched_skills, missing_skills = find_matches(
            resume_text,
            role_data["skills"]
        )

        st.divider()

        left, right = st.columns(2)


        with left:

            st.subheader(
                "✅ Matching Skills"
            )

            if matched_skills:

                for skill in matched_skills:

                    st.success(
                        skill.title()
                    )

            else:

                st.info(
                    "No major matching skills detected."
                )


        with right:

            st.subheader(
                "⚠️ Missing Skills"
            )

            if missing_skills:

                for skill in missing_skills:

                    st.warning(
                        skill.title()
                    )

            else:

                st.success(
                    "No major skill gaps detected."
                )


        # -------------------------------------------------
        # LEARNING RECOMMENDATIONS
        # -------------------------------------------------

        st.divider()

        st.header(
            "🎯 Recommended Learning Plan"
        )


        if missing_skills:

            for number, skill in enumerate(
                missing_skills,
                start=1
            ):

                recommendation = LEARNING_GUIDE.get(

                    skill,

                    f"Develop practical knowledge and project experience in {skill}."
                )

                st.markdown(
                    f"""
                    **Priority {number}: {skill.title()}**

                    {recommendation}
                    """
                )

        else:

            st.success(
                "Your resume already covers the major technical skills required for this role."
            )


        # -------------------------------------------------
        # ALTERNATIVE CAREER RECOMMENDATIONS
        # -------------------------------------------------

        st.divider()

        st.header(
            "💼 Career Role Recommendations"
        )


        recommendations = recommend_alternative_roles(
            resume_text,
            selected_role
        )


        st.write(
            "Based on your resume, these roles currently match your profile:"
        )


        for role, score in recommendations[:5]:

            st.write(
                f"**{role} — {score}%**"
            )

            st.progress(
                min(
                    score / 100,
                    1.0
                )
            )


        # -------------------------------------------------
        # SELECTED ROLE WARNING
        # -------------------------------------------------

        if overall_score < 50:

            best_role, best_score = recommendations[0]

            if best_role != selected_role:

                st.warning(
                    f"""
                    Your current profile has a relatively low match with
                    **{selected_role}**.

                    Based on the resume, your strongest current match is
                    **{best_role} ({best_score}%)**.

                    You can either pursue that role now or develop the
                    missing skills listed above to move toward
                    **{selected_role}**.
                    """
                )


        # -------------------------------------------------
        # EXTRACTED RESUME
        # -------------------------------------------------

        with st.expander(
            "View Extracted Resume Text"
        ):

            st.write(
                resume_text
            )
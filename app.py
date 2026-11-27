
import re
from collections import Counter

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="COMPASS | Learning Discovery",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# DESIGN SYSTEM
# =========================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #10101D;
    --panel: #19192B;
    --panel2: #202039;
    --line: #30304B;
    --white: #F4F2FF;
    --muted: #A5A2BD;
    --violet: #9A7BFF;
    --cyan: #6DDDD0;
    --pink: #FF8FB8;
}

.stApp {
    background:
      radial-gradient(circle at 85% 5%, rgba(111,80,190,.18), transparent 28%),
      var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stSidebar"] {
    background: #151525;
    border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] * {
    color: var(--white);
}
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, p, label {
    color: var(--white);
}
.eyebrow {
    color: var(--cyan);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.4px;
    text-transform: uppercase;
}
.hero {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(38px, 5vw, 61px);
    font-weight: 700;
    line-height: 1.03;
    letter-spacing: -2.8px;
    margin-top: 10px;
}
.subtitle {
    color: var(--muted);
    max-width: 760px;
    font-size: 14px;
    line-height: 1.8;
    margin-top: 12px;
}
.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 700;
    letter-spacing: -.7px;
    margin-top: 18px;
    margin-bottom: 12px;
}
.stat-card {
    background: linear-gradient(145deg, #22223B, #19192B);
    border: 1px solid var(--line);
    border-radius: 15px;
    padding: 18px;
    min-height: 110px;
}
.stat-label {
    color: var(--muted);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
}
.stat-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 30px;
    font-weight: 700;
    margin-top: 8px;
}
.stat-note {
    color: var(--muted);
    font-size: 11px;
    margin-top: 2px;
}
.course-card {
    background: linear-gradient(145deg, #22223A, #19192A);
    border: 1px solid #353550;
    border-radius: 15px;
    padding: 17px;
    min-height: 230px;
    margin-bottom: 12px;
}
.course-category {
    color: var(--cyan);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}
.course-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 18px;
    font-weight: 700;
    margin-top: 10px;
    margin-bottom: 8px;
    line-height: 1.25;
}
.course-description {
    color: #B5B2C9;
    font-size: 12px;
    line-height: 1.6;
    min-height: 58px;
}
.course-meta {
    color: #9C98B7;
    font-size: 11px;
    margin-top: 12px;
}
.score-pill {
    display: inline-block;
    background: rgba(154,123,255,.16);
    color: #C8B9FF;
    border: 1px solid rgba(154,123,255,.32);
    border-radius: 30px;
    padding: 5px 10px;
    font-size: 10px;
    font-weight: 700;
}
.panel {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 15px;
    padding: 18px;
}
.muted {
    color: var(--muted);
    font-size: 12px;
}
.stButton > button, .stDownloadButton > button {
    background: var(--violet);
    color: #11101D;
    border: 0;
    border-radius: 9px;
    font-weight: 800;
    min-height: 42px;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: var(--cyan);
    color: #11101D;
    border: 0;
}
div[data-testid="stMetric"] {
    background: var(--panel);
    border: 1px solid var(--line);
    padding: 12px;
    border-radius: 11px;
}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #202039;
    border-color: #393953;
}
[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 10px;
}
hr {
    border-color: var(--line);
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# LEARNING RESOURCE CATALOGUE
# =========================================================
COURSES = [
    {
        "id": "C001",
        "title": "Python Foundations",
        "category": "Programming",
        "level": "Beginner",
        "duration": "4 weeks",
        "skills": "Python programming variables loops functions",
        "description": "Build a strong Python foundation through programming exercises, functions, data structures and practical mini projects.",
        "format": "Guided course",
        "rating": 4.8
    },
    {
        "id": "C002",
        "title": "Advanced Python Engineering",
        "category": "Programming",
        "level": "Advanced",
        "duration": "6 weeks",
        "skills": "Python OOP APIs testing software engineering",
        "description": "Explore object oriented programming, APIs, testing, reusable architecture and professional Python development.",
        "format": "Project course",
        "rating": 4.7
    },
    {
        "id": "C003",
        "title": "SQL for Data Analysis",
        "category": "Data Science",
        "level": "Beginner",
        "duration": "3 weeks",
        "skills": "SQL queries joins grouping databases",
        "description": "Learn to query relational databases, combine tables, aggregate records and answer analytical questions.",
        "format": "Guided course",
        "rating": 4.9
    },
    {
        "id": "C004",
        "title": "Practical Statistics",
        "category": "Data Science",
        "level": "Intermediate",
        "duration": "5 weeks",
        "skills": "statistics probability distributions hypothesis testing",
        "description": "Understand probability, distributions, sampling, confidence intervals and hypothesis testing with practical examples.",
        "format": "Study track",
        "rating": 4.7
    },
    {
        "id": "C005",
        "title": "Exploratory Data Analysis",
        "category": "Data Science",
        "level": "Intermediate",
        "duration": "4 weeks",
        "skills": "pandas numpy data cleaning visualization statistics",
        "description": "Clean, inspect and explore real-world datasets using Pandas, NumPy and visual analytics.",
        "format": "Project course",
        "rating": 4.8
    },
    {
        "id": "C006",
        "title": "Machine Learning Essentials",
        "category": "AI & Machine Learning",
        "level": "Intermediate",
        "duration": "6 weeks",
        "skills": "machine learning regression classification model evaluation",
        "description": "Understand supervised learning, feature engineering, regression, classification and model evaluation.",
        "format": "Guided course",
        "rating": 4.9
    },
    {
        "id": "C007",
        "title": "Deep Learning Studio",
        "category": "AI & Machine Learning",
        "level": "Advanced",
        "duration": "8 weeks",
        "skills": "neural networks tensorflow pytorch deep learning",
        "description": "Build neural networks and explore backpropagation, optimisation, deep learning architectures and practical applications.",
        "format": "Project course",
        "rating": 4.8
    },
    {
        "id": "C008",
        "title": "Natural Language Processing",
        "category": "AI & Machine Learning",
        "level": "Advanced",
        "duration": "7 weeks",
        "skills": "NLP text classification tokenization transformers language models",
        "description": "Process text data, build text classifiers and explore embeddings, transformers and language applications.",
        "format": "Project course",
        "rating": 4.8
    },
    {
        "id": "C009",
        "title": "Computer Vision Workshop",
        "category": "AI & Machine Learning",
        "level": "Intermediate",
        "duration": "5 weeks",
        "skills": "OpenCV image processing object detection computer vision",
        "description": "Work with images, filters, segmentation and object detection using practical computer vision exercises.",
        "format": "Workshop",
        "rating": 4.6
    },
    {
        "id": "C010",
        "title": "Power BI Analytics",
        "category": "Data Science",
        "level": "Beginner",
        "duration": "3 weeks",
        "skills": "Power BI dashboards DAX data visualization reporting",
        "description": "Create interactive reports, design dashboards and communicate analytical findings through visual storytelling.",
        "format": "Guided course",
        "rating": 4.7
    },
    {
        "id": "C011",
        "title": "Data Engineering Foundations",
        "category": "Data Engineering",
        "level": "Intermediate",
        "duration": "6 weeks",
        "skills": "ETL pipelines SQL Python data warehouses",
        "description": "Learn data ingestion, transformation, pipeline design and the foundations of analytical data platforms.",
        "format": "Study track",
        "rating": 4.8
    },
    {
        "id": "C012",
        "title": "Apache Spark in Practice",
        "category": "Data Engineering",
        "level": "Advanced",
        "duration": "6 weeks",
        "skills": "Spark PySpark distributed computing big data",
        "description": "Process large datasets with distributed computing, Spark transformations and scalable data workflows.",
        "format": "Project course",
        "rating": 4.7
    },
    {
        "id": "C013",
        "title": "Cloud Computing Basics",
        "category": "Cloud & DevOps",
        "level": "Beginner",
        "duration": "3 weeks",
        "skills": "cloud computing AWS Azure infrastructure",
        "description": "Explore cloud concepts, compute, storage, networking and the fundamentals of cloud infrastructure.",
        "format": "Guided course",
        "rating": 4.6
    },
    {
        "id": "C014",
        "title": "Docker and Deployment",
        "category": "Cloud & DevOps",
        "level": "Intermediate",
        "duration": "4 weeks",
        "skills": "Docker containers deployment DevOps CI CD",
        "description": "Containerise applications, configure environments and understand modern software deployment workflows.",
        "format": "Workshop",
        "rating": 4.8
    },
    {
        "id": "C015",
        "title": "Kubernetes Operations",
        "category": "Cloud & DevOps",
        "level": "Advanced",
        "duration": "7 weeks",
        "skills": "Kubernetes containers orchestration DevOps",
        "description": "Explore container orchestration, deployments, services, scaling and cluster operations.",
        "format": "Project course",
        "rating": 4.7
    },
    {
        "id": "C016",
        "title": "Cybersecurity Fundamentals",
        "category": "Cybersecurity",
        "level": "Beginner",
        "duration": "4 weeks",
        "skills": "network security threats vulnerabilities security basics",
        "description": "Learn core security concepts, common threats, network fundamentals and defensive security practices.",
        "format": "Guided course",
        "rating": 4.8
    },
    {
        "id": "C017",
        "title": "Ethical Hacking Lab",
        "category": "Cybersecurity",
        "level": "Intermediate",
        "duration": "6 weeks",
        "skills": "ethical hacking penetration testing Linux network scanning",
        "description": "Practise authorised security testing, reconnaissance, vulnerability assessment and reporting in lab environments.",
        "format": "Hands-on lab",
        "rating": 4.9
    },
    {
        "id": "C018",
        "title": "Security Monitoring with SIEM",
        "category": "Cybersecurity",
        "level": "Advanced",
        "duration": "5 weeks",
        "skills": "SIEM log analysis incident response threat detection",
        "description": "Investigate security events, analyse logs and understand incident detection and response workflows.",
        "format": "Project course",
        "rating": 4.7
    },
    {
        "id": "C019",
        "title": "UI Design Principles",
        "category": "Design",
        "level": "Beginner",
        "duration": "3 weeks",
        "skills": "UI design typography layout color visual hierarchy",
        "description": "Learn visual hierarchy, typography, spacing, colour systems and the foundations of interface design.",
        "format": "Guided course",
        "rating": 4.6
    },
    {
        "id": "C020",
        "title": "UX Research Methods",
        "category": "Design",
        "level": "Intermediate",
        "duration": "4 weeks",
        "skills": "UX research usability interviews user testing",
        "description": "Plan user interviews, usability tests and research activities to understand product experiences.",
        "format": "Study track",
        "rating": 4.7
    },
    {
        "id": "C021",
        "title": "Figma Interface Prototyping",
        "category": "Design",
        "level": "Intermediate",
        "duration": "3 weeks",
        "skills": "Figma prototyping components design systems",
        "description": "Create interactive prototypes, reusable components and consistent interface design systems.",
        "format": "Workshop",
        "rating": 4.8
    },
    {
        "id": "C022",
        "title": "Time Series Forecasting",
        "category": "AI & Machine Learning",
        "level": "Advanced",
        "duration": "6 weeks",
        "skills": "time series forecasting ARIMA trends seasonality",
        "description": "Analyse temporal data, identify trends and seasonality, and build forecasting workflows.",
        "format": "Project course",
        "rating": 4.7
    },
    {
        "id": "C023",
        "title": "Recommendation Systems",
        "category": "AI & Machine Learning",
        "level": "Advanced",
        "duration": "5 weeks",
        "skills": "recommendation systems collaborative filtering content based ranking",
        "description": "Explore content-based recommendations, collaborative filtering, ranking and evaluation strategies.",
        "format": "Project course",
        "rating": 4.9
    },
    {
        "id": "C024",
        "title": "Git and GitHub Workflow",
        "category": "Programming",
        "level": "Beginner",
        "duration": "2 weeks",
        "skills": "Git GitHub version control collaboration",
        "description": "Learn version control, branching, commits, pull requests and collaborative development workflows.",
        "format": "Workshop",
        "rating": 4.8
    },
    {
        "id": "C025",
        "title": "API Development with FastAPI",
        "category": "Programming",
        "level": "Intermediate",
        "duration": "4 weeks",
        "skills": "Python FastAPI REST APIs backend development",
        "description": "Build Python APIs, validate data, manage endpoints and connect backend services.",
        "format": "Project course",
        "rating": 4.8
    },
    {
        "id": "C026",
        "title": "Data Storytelling",
        "category": "Data Science",
        "level": "Intermediate",
        "duration": "3 weeks",
        "skills": "data storytelling visualisation communication dashboards",
        "description": "Turn analytical findings into clear narratives, effective visuals and evidence-based presentations.",
        "format": "Study track",
        "rating": 4.6
    },
    {
        "id": "C027",
        "title": "MLOps Foundations",
        "category": "Cloud & DevOps",
        "level": "Advanced",
        "duration": "6 weeks",
        "skills": "MLOps machine learning deployment model monitoring pipelines",
        "description": "Explore model deployment, experiment tracking, monitoring and repeatable machine learning workflows.",
        "format": "Project course",
        "rating": 4.8
    },
    {
        "id": "C028",
        "title": "Linux Command Line",
        "category": "Cybersecurity",
        "level": "Beginner",
        "duration": "2 weeks",
        "skills": "Linux shell terminal commands filesystem",
        "description": "Navigate the Linux command line, manage files, understand permissions and automate basic tasks.",
        "format": "Hands-on lab",
        "rating": 4.7
    },
    {
        "id": "C029",
        "title": "Data Structures and Algorithms",
        "category": "Programming",
        "level": "Intermediate",
        "duration": "6 weeks",
        "skills": "algorithms data structures complexity Python problem solving",
        "description": "Practise arrays, trees, graphs, searching, sorting and algorithmic problem-solving techniques.",
        "format": "Study track",
        "rating": 4.9
    },
    {
        "id": "C030",
        "title": "Big Data Visualisation",
        "category": "Data Engineering",
        "level": "Intermediate",
        "duration": "4 weeks",
        "skills": "big data visualisation dashboards analytics data processing",
        "description": "Explore ways to summarise, visualise and communicate insights from large-scale datasets.",
        "format": "Project course",
        "rating": 4.6
    }
]

catalog = pd.DataFrame(COURSES)


# =========================================================
# TEXT PROCESSING — NUMPY TF-IDF ENGINE
# =========================================================
STOP_WORDS = {
    "the", "and", "for", "with", "from", "into", "your",
    "this", "that", "are", "you", "through", "using",
    "learn", "learning", "build", "explore", "understand",
    "practical", "course", "basics", "foundation"
}


def tokenize(text):
    words = re.findall(r"[a-zA-Z0-9+#]+", str(text).lower())
    return [
        word for word in words
        if len(word) > 1 and word not in STOP_WORDS
    ]


def build_tfidf(documents):
    """
    Small, transparent TF-IDF implementation using NumPy.
    No SciPy or scikit-learn dependency.
    """
    tokenised = [tokenize(doc) for doc in documents]

    vocabulary = sorted({
        token
        for tokens in tokenised
        for token in tokens
    })

    word_index = {
        word: index
        for index, word in enumerate(vocabulary)
    }

    n_docs = len(tokenised)
    matrix = np.zeros(
        (n_docs, len(vocabulary)),
        dtype=np.float64
    )

    document_frequency = np.zeros(
        len(vocabulary),
        dtype=np.float64
    )

    for row, tokens in enumerate(tokenised):
        counts = Counter(tokens)

        for word, count in counts.items():
            col = word_index[word]
            matrix[row, col] = count

        for word in set(tokens):
            document_frequency[word_index[word]] += 1

    # Smoothed inverse document frequency.
    idf = np.log(
        (1 + n_docs) / (1 + document_frequency)
    ) + 1

    tf = matrix.copy()

    row_totals = tf.sum(axis=1, keepdims=True)
    row_totals[row_totals == 0] = 1
    tf = tf / row_totals

    tfidf = tf * idf

    # L2 normalisation.
    norms = np.linalg.norm(tfidf, axis=1, keepdims=True)
    norms[norms == 0] = 1
    tfidf = tfidf / norms

    return tfidf, vocabulary, idf, word_index


def vectorise_query(query, vocabulary, idf, word_index):
    tokens = tokenize(query)
    counts = Counter(tokens)

    vector = np.zeros(len(vocabulary), dtype=np.float64)

    for word, count in counts.items():
        if word in word_index:
            vector[word_index[word]] = count

    total = vector.sum()
    if total:
        vector = vector / total

    vector = vector * idf

    norm = np.linalg.norm(vector)
    if norm:
        vector = vector / norm

    return vector


def cosine_scores(matrix, query_vector):
    return matrix @ query_vector


def resource_text(row):
    return (
        str(row["title"]) + " "
        + str(row["category"]) + " "
        + str(row["level"]) + " "
        + str(row["skills"]) + " "
        + str(row["description"]) + " "
        + str(row["format"])
    )


documents = [
    resource_text(row)
    for _, row in catalog.iterrows()
]

tfidf_matrix, vocabulary, idf, word_index = build_tfidf(
    documents
)


# =========================================================
# RECOMMENDATION ENGINE
# =========================================================
def get_recommendations(
    interests,
    level,
    goal,
    top_n=8,
    exclude_id=None
):
    query_parts = list(interests)

    if level != "Any level":
        query_parts.append(level)

    query_parts.append(goal)

    query = " ".join(query_parts)

    query_vector = vectorise_query(
        query,
        vocabulary,
        idf,
        word_index
    )

    scores = cosine_scores(
        tfidf_matrix,
        query_vector
    )

    results = catalog.copy()
    results["similarity"] = scores

    if level != "Any level":
        # Small preference boost for the requested level.
        results["level_match"] = (
            results["level"] == level
        ).astype(float)
    else:
        results["level_match"] = 0.0

    # Rating is a small secondary signal, not the main ranking.
    rating_signal = (
        results["rating"].to_numpy() - 3.0
    ) / 2.0

    results["recommendation_score"] = (
        0.82 * results["similarity"]
        + 0.13 * results["level_match"]
        + 0.05 * rating_signal
    )

    if interests:
        results["interest_match"] = results["category"].isin(
            interests
        )
    else:
        results["interest_match"] = False

    if exclude_id:
        results = results[
            results["id"] != exclude_id
        ]

    results = results.sort_values(
        "recommendation_score",
        ascending=False
    )

    return results.head(top_n).reset_index(drop=True)


def get_similar_items(course_id, top_n=6):
    matches = catalog.index[
        catalog["id"] == course_id
    ].tolist()

    if not matches:
        return pd.DataFrame()

    index = matches[0]
    scores = tfidf_matrix @ tfidf_matrix[index]

    result = catalog.copy()
    result["similarity"] = scores
    result = result[result["id"] != course_id]

    return (
        result.sort_values("similarity", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )


# =========================================================
# UI HELPERS
# =========================================================
def page_header(kicker, title, description):
    st.markdown(
        f"<div class='eyebrow'>{kicker}</div>",
        unsafe_allow_html=True
    )
    st.markdown(
        f"<div class='hero'>{title}</div>",
        unsafe_allow_html=True
    )
    st.markdown(
        f"<div class='subtitle'>{description}</div>",
        unsafe_allow_html=True
    )
    st.write("")


def stat_card(label, value, note):
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">{label}</div>
            <div class="stat-value">{value}</div>
            <div class="stat-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def course_card(row, score=None):
    score_html = ""

    if score is not None:
        score_html = (
            f"<span class='score-pill'>"
            f"{max(0, min(100, score * 100)):.0f}% MATCH"
            f"</span>"
        )

    st.markdown(
        f"""
        <div class="course-card">
            <div class="course-category">
                {row['category']}
            </div>
            <div class="course-title">
                {row['title']}
            </div>
            <div class="course-description">
                {row['description']}
            </div>
            <div style="margin-top:12px">
                {score_html}
            </div>
            <div class="course-meta">
                {row['level']} &nbsp; · &nbsp;
                {row['duration']} &nbsp; · &nbsp;
                ★ {row['rating']}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# SIDEBAR — PERSONALISATION
# =========================================================
st.sidebar.markdown("## ✳ COMPASS")
st.sidebar.markdown(
    "<div class='muted'>PERSONALISED LEARNING DISCOVERY</div>",
    unsafe_allow_html=True
)
st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Discover",
        "Similar Resources",
        "Catalogue",
        "How It Works"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("### YOUR LEARNING PROFILE")

categories = sorted(catalog["category"].unique())

interests = st.sidebar.multiselect(
    "Choose your interests",
    categories,
    default=["AI & Machine Learning", "Data Science"]
)

level = st.sidebar.selectbox(
    "Your current skill level",
    ["Any level", "Beginner", "Intermediate", "Advanced"],
    index=2
)

goal = st.sidebar.text_area(
    "What do you want to learn?",
    value="Build practical projects and improve technical skills",
    height=100,
    help="Example: I want to build machine learning applications."
)

st.sidebar.caption(
    "Your choices shape the recommendation profile."
)


# =========================================================
# PAGE 1 — DISCOVER
# =========================================================
if page == "Discover":

    page_header(
        "YOUR PERSONAL DISCOVERY SPACE / 01",
        "Find your next skill.",
        "A learning catalogue that adapts to your interests, "
        "experience and goals. Explore resources selected for your "
        "next step."
    )

    recommendations = get_recommendations(
        interests=interests,
        level=level,
        goal=goal,
        top_n=12
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        stat_card(
            "Learning resources",
            f"{len(catalog)}",
            "Available in the catalogue"
        )
    with c2:
        stat_card(
            "Interest areas",
            f"{len(interests)}",
            "Selected by you"
        )
    with c3:
        stat_card(
            "Recommended",
            f"{len(recommendations)}",
            "Ranked for your profile"
        )
    with c4:
        stat_card(
            "Skill level",
            level.replace(" level", ""),
            "Your selected experience"
        )

    st.markdown(
        "<div class='section-title'>Your discovery feed</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='muted'>"
        "Recommendations are ranked using content similarity, "
        "skill-level preference and a small rating signal."
        "</div>",
        unsafe_allow_html=True
    )

    if not interests and not goal.strip():
        st.warning(
            "Select an interest or enter a learning goal "
            "to personalise recommendations."
        )

    for start in range(0, len(recommendations), 3):
        cols = st.columns(3)

        for col, (_, row) in zip(
            cols,
            recommendations.iloc[start:start + 3].iterrows()
        ):
            with col:
                course_card(
                    row,
                    row["recommendation_score"]
                )

    st.markdown(
        "<div class='section-title'>Your interest landscape</div>",
        unsafe_allow_html=True
    )

    if interests:
        interest_counts = (
            catalog[catalog["category"].isin(interests)]
            ["category"]
            .value_counts()
            .rename_axis("category")
            .reset_index(name="resources")
        )
    else:
        interest_counts = (
            catalog["category"]
            .value_counts()
            .rename_axis("category")
            .reset_index(name="resources")
        )

    fig = px.bar(
        interest_counts,
        x="category",
        y="resources",
        color="category",
        color_discrete_sequence=[
            "#9A7BFF", "#6DDDD0", "#FF8FB8",
            "#F2B66D", "#7DA9FF", "#A4D18D"
        ]
    )

    fig.update_layout(
        height=300,
        paper_bgcolor="#19192B",
        plot_bgcolor="#19192B",
        font=dict(color="#F4F2FF", family="DM Sans"),
        showlegend=False,
        margin=dict(l=15, r=15, t=20, b=70),
        xaxis=dict(gridcolor="#30304B"),
        yaxis=dict(gridcolor="#30304B")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown(
        "<div class='muted'>"
        "The catalogue is a curated demonstration dataset. "
        "It does not represent live courses or external providers."
        "</div>",
        unsafe_allow_html=True
    )


# =========================================================
# PAGE 2 — SIMILAR RESOURCES
# =========================================================
elif page == "Similar Resources":

    page_header(
        "CONTENT SIMILARITY / 02",
        "One resource leads to another.",
        "Choose a resource to discover related topics using "
        "text-based similarity across descriptions, skills and levels."
    )

    selected_title = st.selectbox(
        "Choose a starting resource",
        catalog["title"].tolist()
    )

    selected_row = catalog[
        catalog["title"] == selected_title
    ].iloc[0]

    st.markdown(
        "<div class='section-title'>Selected resource</div>",
        unsafe_allow_html=True
    )

    course_card(selected_row)

    similar = get_similar_items(
        selected_row["id"],
        top_n=9
    )

    st.markdown(
        "<div class='section-title'>You may also explore</div>",
        unsafe_allow_html=True
    )

    for start in range(0, len(similar), 3):
        cols = st.columns(3)

        for col, (_, row) in zip(
            cols,
            similar.iloc[start:start + 3].iterrows()
        ):
            with col:
                course_card(row, row["similarity"])

    if not similar.empty:
        st.markdown(
            "<div class='section-title'>Similarity comparison</div>",
            unsafe_allow_html=True
        )

        chart_data = similar.sort_values(
            "similarity",
            ascending=True
        )

        fig = px.bar(
            chart_data,
            x="similarity",
            y="title",
            orientation="h",
            color="similarity",
            color_continuous_scale=["#6DDDD0", "#9A7BFF"]
        )

        fig.update_layout(
            height=390,
            paper_bgcolor="#19192B",
            plot_bgcolor="#19192B",
            font=dict(color="#F4F2FF", family="DM Sans"),
            margin=dict(l=10, r=15, t=20, b=15),
            xaxis=dict(gridcolor="#30304B"),
            yaxis=dict(gridcolor="#30304B"),
            coloraxis_showscale=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================================================
# PAGE 3 — CATALOGUE
# =========================================================
elif page == "Catalogue":

    page_header(
        "RESOURCE LIBRARY / 03",
        "Browse the collection.",
        "Search and filter the full learning catalogue. "
        "Explore available topics, levels and formats."
    )

    search = st.text_input(
        "Search resources",
        placeholder="Search Python, machine learning, SQL..."
    )

    c1, c2 = st.columns(2)

    with c1:
        category_filter = st.multiselect(
            "Categories",
            categories,
            default=categories
        )

    with c2:
        level_filter = st.multiselect(
            "Skill levels",
            ["Beginner", "Intermediate", "Advanced"],
            default=["Beginner", "Intermediate", "Advanced"]
        )

    filtered = catalog[
        catalog["category"].isin(category_filter)
        & catalog["level"].isin(level_filter)
    ].copy()

    if search.strip():
        searchable = (
            filtered["title"] + " "
            + filtered["category"] + " "
            + filtered["skills"] + " "
            + filtered["description"]
        ).str.lower()

        filtered = filtered[
            searchable.str.contains(
                re.escape(search.strip().lower()),
                regex=True,
                na=False
            )
        ]

    st.markdown(
        f"<div class='muted'>"
        f"{len(filtered)} resources found"
        f"</div>",
        unsafe_allow_html=True
    )

    st.dataframe(
        filtered[
            [
                "id", "title", "category",
                "level", "duration", "format", "rating"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

    if not filtered.empty:
        st.markdown(
            "<div class='section-title'>Catalogue overview</div>",
            unsafe_allow_html=True
        )

        category_summary = (
            filtered["category"]
            .value_counts()
            .rename_axis("category")
            .reset_index(name="resources")
        )

        fig = px.pie(
            category_summary,
            names="category",
            values="resources",
            hole=0.58,
            color_discrete_sequence=[
                "#9A7BFF", "#6DDDD0", "#FF8FB8",
                "#F2B66D", "#7DA9FF", "#A4D18D"
            ]
        )

        fig.update_layout(
            height=360,
            paper_bgcolor="#19192B",
            font=dict(color="#F4F2FF"),
            margin=dict(l=15, r=15, t=20, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.download_button(
        "Export filtered catalogue",
        filtered.to_csv(index=False).encode("utf-8"),
        "compass_catalogue.csv",
        "text/csv"
    )


# =========================================================
# PAGE 4 — HOW IT WORKS
# =========================================================
elif page == "How It Works":

    page_header(
        "ENGINE NOTES / 04",
        "Behind the recommendations.",
        "COMPASS uses a transparent content-based recommendation "
        "pipeline to compare learning resources with a user's goals."
    )

    st.markdown(
        "<div class='section-title'>Recommendation pipeline</div>",
        unsafe_allow_html=True
    )

    steps = [
        (
            "01",
            "Build the resource profile",
            "Combine each resource's title, category, level, skills "
            "and description into a text document."
        ),
        (
            "02",
            "Tokenise the content",
            "Convert text into normalised lowercase tokens and "
            "remove common stop words."
        ),
        (
            "03",
            "Calculate TF-IDF",
            "Weight terms using term frequency and inverse document "
            "frequency to represent informative words."
        ),
        (
            "04",
            "Create the user query",
            "Combine selected interests, skill level and the user's "
            "learning goal into a preference profile."
        ),
        (
            "05",
            "Rank recommendations",
            "Compare the user vector with resource vectors using "
            "cosine similarity, then add small level and rating signals."
        )
    ]

    for number, title, description in steps:
        st.markdown(
            f"""
            <div class="panel" style="margin-bottom:10px">
                <div class="eyebrow">{number} / PROCESS</div>
                <div style="font-size:18px;font-weight:700;margin:7px 0">
                    {title}
                </div>
                <div class="muted">{description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        "<div class='section-title'>Ranking formula</div>",
        unsafe_allow_html=True
    )

    st.latex(
        r"Score = 0.82S + 0.13L + 0.05R"
    )

    st.markdown("""
    - **S:** Cosine similarity between the user profile and resource.
    - **L:** Skill-level match indicator.
    - **R:** Normalised resource rating signal.

    The weights are demonstration settings, not learned parameters.
    """)

    st.markdown(
        "<div class='section-title'>Technical limitations</div>",
        unsafe_allow_html=True
    )

    st.info(
        "This is a content-based demonstration recommender. "
        "It does not learn from user behaviour, clicks, ratings "
        "or collaborative filtering. Its catalogue and ratings "
        "are illustrative, not live provider data."
    )


# =========================================================
# FOOTER
# =========================================================
st.divider()

st.markdown(
    "<div class='muted'>"
    "✳ COMPASS · INTELLIGENT LEARNING DISCOVERY · "
    "DAY 11 OF 60 · BUILT WITH PYTHON"
    "</div>",
    unsafe_allow_html=True
)

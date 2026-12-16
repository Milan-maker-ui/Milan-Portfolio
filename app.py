"""Optional FastAPI backend for the Milan Arote portfolio.

GitHub Pages hosts the static website only. Run this API separately if needed:
    pip install -r requirements.txt
    uvicorn app:app --reload
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Milan Arote Portfolio API",
    description="A small API exposing public portfolio profile and project information.",
    version="1.0.0",
)


class Project(BaseModel):
    name: str
    description: str
    technologies: list[str]
    github_url: str


PROFILE = {
    "name": "Milan Arote",
    "title": "Junior AI/ML Engineer | Data Scientist | Python | Data Analytics | LLMs",
    "location": "India",
    "relocation": "Open to relocate to Japan",
    "email": "arotemilan@gmail.com",
    "github": "https://github.com/Milan-maker-ui",
    "linkedin": "https://www.linkedin.com/in/milan-arote-0652872a5/",
}

PROJECTS = [
    Project(
        name="Legal AI Assistant",
        description="RAG-based document question-answering application using semantic search and vector retrieval.",
        technologies=["Python", "FastAPI", "FAISS", "SentenceTransformers", "LLM"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="AI Music Emotion Assistant",
        description="AI application combining emotion detection, multilingual input, emotion-aware chat and music recommendations.",
        technologies=["Python", "Machine Learning", "NLP", "Docker"],
        github_url="https://github.com/Milan-maker-ui/AI-Music-Emotion-Assistant-",
    ),
    Project(
        name="Image Caption Generator",
        description="Deep-learning project exploring image features and automatic caption generation with a CNN-LSTM approach.",
        technologies=["Python", "CNN", "LSTM", "TensorFlow", "Keras"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Flower Image Classification",
        description="CNN-based image classifier that recognises flower species from photographs.",
        technologies=["Python", "CNN", "Deep Learning", "Computer Vision"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Breast Cancer Prediction",
        description="Classification model predicting malignant or benign tumours from diagnostic measurements.",
        technologies=["Python", "Machine Learning", "Classification", "Pandas"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Text Sentiment Analysis",
        description="NLP project classifying text as positive, negative or neutral.",
        technologies=["Python", "NLP", "Machine Learning", "Text Classification"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Power BI Sales Dashboard",
        description="Interactive Power BI dashboard presenting sales KPIs, trends and breakdowns.",
        technologies=["Power BI", "Data Visualization", "Sales Analytics", "EDA"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Spam Message Classifier",
        description="Text-classification model separating spam from legitimate messages.",
        technologies=["Python", "NLP", "Machine Learning", "Text Classification"],
        github_url="https://github.com/Milan-maker-ui?tab=repositories",
    ),
    Project(
        name="Movie Recommendation System",
        description="Content-based recommender suggesting similar movies from genres, keywords, cast, director and overview, with a Streamlit interface.",
        technologies=["Python", "Machine Learning", "Streamlit", "Cosine Similarity"],
        github_url="https://github.com/Milan-maker-ui/Movie-Recommendation-System",
    ),
]


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Milan Arote Portfolio API is running"}


@app.get("/api/profile")
def get_profile():
    return PROFILE


@app.get("/api/projects", response_model=list[Project])
def get_projects():
    return PROJECTS

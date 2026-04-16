import re
import spacy

nlp = spacy.load("en_core_web_sm")

COMMON_SKILLS = {
    "python", "java", "c++", "sql", "mysql", "postgresql", "mongodb",
    "machine learning", "deep learning", "nlp", "computer vision",
    "tensorflow", "pytorch", "keras", "scikit-learn",
    "aws", "azure", "gcp", "docker", "kubernetes",
    "git", "github", "linux", "flask", "fastapi", "streamlit",
    "html", "css", "javascript", "react", "node.js",
    "data structures", "algorithms", "oop", "api", "rest api"
}


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text: str):
    text_clean = clean_text(text)
    found = set()

    for skill in COMMON_SKILLS:
        if skill in text_clean:
            found.add(skill)

    return sorted(found)


def extract_keywords_spacy(text: str, top_n: int = 20):
    doc = nlp(text)
    keywords = []

    for token in doc:
        if (
            token.is_alpha
            and not token.is_stop
            and not token.is_punct
            and token.pos_ in {"NOUN", "PROPN", "ADJ"}
        ):
            keywords.append(token.lemma_.lower())

    freq = {}
    for word in keywords:
        freq[word] = freq.get(word, 0) + 1

    sorted_keywords = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [word for word, _ in sorted_keywords[:top_n]]


def split_resume_sections(text: str):
    patterns = {
        "education": r"(education[\s\S]*?)(experience|projects|skills|$)",
        "experience": r"(experience[\s\S]*?)(projects|skills|education|$)",
        "projects": r"(projects[\s\S]*?)(skills|education|experience|$)",
        "skills": r"(skills[\s\S]*?)(education|experience|projects|$)",
    }

    text_lower = text.lower()
    sections = {}

    for key, pattern in patterns.items():
        match = re.search(pattern, text_lower)
        sections[key] = match.group(1).strip() if match else ""

    return sections
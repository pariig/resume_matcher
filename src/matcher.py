from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_similarity(resume_text: str, jd_text: str) -> float:
    embeddings = model.encode([resume_text, jd_text], convert_to_tensor=True)
    score = util.cos_sim(embeddings[0], embeddings[1]).item()
    return round(score * 100, 2)


def keyword_overlap(resume_skills, jd_skills):
    resume_set = set(resume_skills)
    jd_set = set(jd_skills)

    matched = sorted(list(resume_set.intersection(jd_set)))
    missing = sorted(list(jd_set - resume_set))

    if len(jd_set) == 0:
        ats_score = 0.0
    else:
        ats_score = round((len(matched) / len(jd_set)) * 100, 2)

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "ats_keyword_score": ats_score
    }
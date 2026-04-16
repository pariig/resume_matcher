def generate_tailored_resume(master_resume: str, matched_skills, missing_skills, jd_keywords):
    lines = []
    lines.append("TAILORED RESUME SUGGESTIONS")
    lines.append("=" * 40)
    lines.append("")
    lines.append("1. Highlight these matched skills prominently:")
    lines.append(", ".join(matched_skills) if matched_skills else "No strong matched skills found.")
    lines.append("")
    lines.append("2. Missing skills from the JD:")
    lines.append(", ".join(missing_skills) if missing_skills else "No major missing skills found.")
    lines.append("")
    lines.append("3. Important JD keywords to reflect in resume wording:")
    lines.append(", ".join(jd_keywords[:15]) if jd_keywords else "No keywords extracted.")
    lines.append("")
    lines.append("4. Original Master Resume Content:")
    lines.append(master_resume[:3000])  # keep preview manageable
    lines.append("")
    lines.append("5. Recommendation:")
    lines.append(
        "Reorder your resume so the most relevant projects, skills, and experiences appear first. "
        "Use the exact JD wording where truthful, but do not add fake experience or fake tools."
    )
    return "\n".join(lines)
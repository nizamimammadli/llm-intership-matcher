def keyword_match(student, job):
    student_skills = set(skill.lower() for skill in student.get("skills", []))
    required_skills = set(skill.lower() for skill in job.get("required_skills", []))

    if not required_skills:
        return {
            "match_score": 0,
            "suitability": "Poor Match",
            "matched_skills": [],
            "missing_skills": [],
            "explanation": "No required skills were provided for this job."
        }

    matched = student_skills.intersection(required_skills)
    missing = required_skills.difference(student_skills)

    score = int((len(matched) / len(required_skills)) * 100)

    if score >= 70:
        suitability = "Good Match"
    elif score >= 40:
        suitability = "Medium Match"
    else:
        suitability = "Poor Match"

    return {
        "match_score": score,
        "suitability": suitability,
        "matched_skills": list(matched),
        "missing_skills": list(missing),
        "explanation": f"The baseline system matched {len(matched)} out of {len(required_skills)} required skills."
    }
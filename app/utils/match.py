def extract_matched_skills(candidate_skills: str, skills_required: list):
    candidate_lower= []

    for skill in candidate_skills:
        candidate_lower.append(skill.lower())    

    skill_matched= []

    for skill in skills_required:
        if skill in candidate_lower:
            skill_matched.append(skill)
            
    return skill_matched

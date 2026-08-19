def calculate_skill_score(
    resume_skills,
    required_skills
):

    if not required_skills:

        return 100.0

    matched = resume_skills.intersection(
        required_skills
    )

    score = (
        len(matched) /
        len(required_skills)
    ) * 100

    return round(
        score,
        2
    )


def calculate_experience_score(
    candidate_experience,
    required_experience
):

    if required_experience <= 0:

        return 100.0

    if candidate_experience is None:

        return 0.0

    if candidate_experience >= required_experience:

        return 100.0

    score = (
        candidate_experience /
        required_experience
    ) * 100

    return round(
        min(score, 100),
        2
    )


def calculate_education_score(
    resume_text,
    required_education
):

    if not required_education:

        return 100.0

    text = resume_text.lower()

    for education in required_education:

        if education.lower() in text:

            return 100.0

    return 0.0


def calculate_final_score(
    skill_score,
    semantic_score,
    experience_score,
    education_score
):

    final_score = (

        skill_score * 0.40

        + semantic_score * 0.25

        + experience_score * 0.20

        + education_score * 0.15
    )

    return round(
        final_score,
        2
    )
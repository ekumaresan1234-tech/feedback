def generate_feedback(resume):

    score = 50

    strengths = []

    weaknesses = []

    suggestions = []

    if "Python" in resume:
        score += 10
        strengths.append("Python skill found")
    else:
        weaknesses.append("Python skill missing")
        suggestions.append("Add Python skills")

    if "Django" in resume:
        score += 10
        strengths.append("Django experience found")
    else:
        weaknesses.append("Django not mentioned")
        suggestions.append("Mention Django projects")

    if "REST API" in resume:
        score += 10
        strengths.append("REST API knowledge")
    else:
        weaknesses.append("REST API missing")
        suggestions.append("Add REST API experience")

    if len(resume) > 500:
        score += 20
    else:
        weaknesses.append("Resume is too short")
        suggestions.append("Add more project details")

    if score > 100:
        score = 100

    return {
        "score": score,
        "strengths": "\n".join(strengths),
        "weaknesses": "\n".join(weaknesses),
        "suggestions": "\n".join(suggestions)
    }
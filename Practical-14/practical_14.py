"""Practical 14: Recommend electives from student interests and skills."""

COURSES = {
    "Artificial Intelligence": {"interests": {"ai", "problem solving"}, "skills": {"python", "math"}},
    "Data Science": {"interests": {"data", "statistics"}, "skills": {"python", "statistics"}},
    "Cyber Security": {"interests": {"security", "networking"}, "skills": {"networking", "linux"}},
    "Cloud Computing": {"interests": {"cloud", "systems"}, "skills": {"linux", "networking"}},
    "Web Development": {"interests": {"web", "design"}, "skills": {"html", "javascript"}},
    "Machine Learning": {"interests": {"ai", "data"}, "skills": {"python", "math"}},
}

def recommend_courses(interests, skills):
    interests, skills = set(interests), set(skills)
    scored = []
    for course, requirements in COURSES.items():
        interest_match = len(interests & requirements["interests"])
        skill_match = len(skills & requirements["skills"])
        score = 2 * interest_match + skill_match
        if score:
            scored.append((score, course, interest_match, skill_match))
    return sorted(scored, reverse=True)

if __name__ == "__main__":
    student_interests = {"ai", "data"}
    student_skills = {"python", "math"}
    print("Interests:", sorted(student_interests))
    print("Skills:", sorted(student_skills))
    print("\nRecommended electives:")
    for score, course, im, sm in recommend_courses(student_interests, student_skills):
        print(f"{course}: score={score} (interest matches={im}, skill matches={sm})")

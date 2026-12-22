# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 3 - Knowledge Representation and Reasoning
# Practical : 14 - University Course Advisory System

# Each elective has related interests, required skills and a minimum semester.
ELECTIVES = {
    "Machine Learning": {"interests": {"ai", "data", "maths"}, "skills": {"python", "statistics"}, "semester": 5},
    "Computer Vision": {"interests": {"ai", "images"}, "skills": {"python", "linear algebra"}, "semester": 5},
    "Web Development": {"interests": {"web", "design"}, "skills": {"html", "javascript"}, "semester": 3},
    "Cyber Security": {"interests": {"security", "networks"}, "skills": {"networking", "linux"}, "semester": 5},
    "Data Visualization": {"interests": {"data", "design"}, "skills": {"python"}, "semester": 3},
    "Cloud Computing": {"interests": {"networks", "web"}, "skills": {"linux"}, "semester": 5},
    "Game Development": {"interests": {"games", "design"}, "skills": {"c++"}, "semester": 3},
}


def recommend(student):
    results = []
    for course, info in ELECTIVES.items():
        matched = info["interests"] & student["interests"]
        # Rule 1: IF no interest matches THEN do not recommend
        if not matched:
            continue
        # Rule 2: IF the semester is too low THEN do not recommend
        if student["semester"] < info["semester"]:
            continue
        # Rule 3: score = 60% interest match + 40% skill match
        have = info["skills"] & student["skills"]
        missing = info["skills"] - student["skills"]
        score = 60 * len(matched) / len(info["interests"]) + 40 * len(have) / len(info["skills"])
        results.append((score, course, matched, missing))
    results.sort(key=lambda r: (-r[0], r[1]))
    return results


def show(student):
    print(f"\n{student['name']} (semester {student['semester']})")
    print("  Interests:", ", ".join(sorted(student["interests"])))
    print("  Skills   :", ", ".join(sorted(student["skills"])) or "none")
    results = recommend(student)
    if not results:
        print("  No suitable elective found, please meet the faculty advisor.")
    for rank, (score, course, matched, missing) in enumerate(results[:3], start=1):
        print(f"  {rank}. {course} (score {score:.0f}/100)")
        print("     because you like:", ", ".join(sorted(matched)))
        if missing:
            print("     learn first     :", ", ".join(sorted(missing)))


def main():
    students = [
        {"name": "Divyansh", "semester": 5, "interests": {"ai", "data"}, "skills": {"python", "statistics"}},
        {"name": "Priya", "semester": 3, "interests": {"design", "web"}, "skills": {"html"}},
        {"name": "Rohan", "semester": 5, "interests": {"security", "networks"}, "skills": {"linux"}},
        {"name": "Sneha", "semester": 1, "interests": {"music"}, "skills": set()},
    ]
    print("UNIVERSITY COURSE ADVISORY SYSTEM")
    for student in students:
        show(student)


if __name__ == "__main__":
    main()

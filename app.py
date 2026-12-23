
from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Career suggestion page
@app.route("/suggest", methods=["POST"])
def suggest():

    name = request.form["name"]
    skills = request.form.getlist("skills")
    interest = request.form["interest"]

    # Career and required skills
    careers = {
        "Data Analyst": ["Python", "SQL", "Excel"],
        "Data Scientist": ["Python", "SQL", "Machine Learning"],
        "Web Developer": ["HTML", "CSS", "JavaScript"],
        "Software Developer": ["Java", "C++", "Python"],
        "BI Analyst": ["SQL", "Excel", "Tableau"],
        "ML Engineer": ["Python", "Machine Learning"]
    }

    results = []

    # Compare user skills with career skills
    for career, required_skills in careers.items():

        matching_skills = set(skills) & set(required_skills)

        score = len(matching_skills)

        if score > 0:
            results.append((career, score))

    # Display highest matching careers first
    results.sort(key=lambda x: x[1], reverse=True)

    return render_template(
        "result.html",
        name=name,
        results=results,
        interest=interest
    )


# Run website
if __name__ == "__main__":
    app.run(debug=True)

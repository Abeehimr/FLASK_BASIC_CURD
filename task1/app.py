from flask import Flask, render_template

app = Flask(__name__)


about_data = {
    "Name": "John Doe",
    "Age": 30,
    "Occupation": "Software Developer",
    "Hobbies": ["Coding", "Traveling", "Cooking"],
    "Education": "Bachelor's Degree in Computer Science",
    "Experience": "5 years in software development",
    "Projects": ["Project A", "Project B", "Project C"]
}
skills_data = {
    "Programming Languages": ["Python", "JavaScript", "C++"],
    "Frameworks": ["Flask", "Django", "React"],
    "Databases": ["MySQL", "PostgreSQL", "MongoDB"],
    "Tools": ["Git", "Docker", "AWS"]
}

links = {
    "home" : "/",
    "about" : "/about",
    "skills" : "/skills"
}

@app.route("/")
def home():
    return render_template("home.html", links=links)

@app.route("/about")
def about():
    return render_template("about.html", about=about_data, links=links)

@app.route("/skills")
def skills():
    return render_template("skills.html", skills=skills_data, links=links)


def main():
    app.run(debug=True)
    
if __name__ == "__main__":
    main()

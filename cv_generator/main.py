import json
import logging
from math import exp
from cv_generator.models import (
    PDFData,
    Resume,
    Profile,
    Experience,
    Course,
    Skill,
    Config,
)
from jinja2 import Template
import os

html_resume_template: Template
html_experience_template: Template
html_course_template: Template


def main():
    with open("config.json", "r") as file:
        config_str = json.loads(file.read())

    if config_str is None:
        logging.error("Config is missing.")
        return

    config = Config(**config_str)

    load_html_templates()

    for resume in config.resumes:
        resume_data = parse_resume_config(
            resume, config.profile, config.experiences, config.skills, config.courses
        )
        generate_pdf(resume.name, resume_data)


def load_html_templates():
    global html_resume_template
    global html_experience_template
    global html_course_template

    with open("templates/resume.html", "r") as file:
        html_resume_template = Template(file.read())

    with open("templates/experience.html", "r") as file:
        html_experience_template = Template(file.read())

    with open("templates/course.html", "r") as file:
        html_course_template = Template(file.read())


def parse_resume_config(
    resume: Resume,
    profile: Profile,
    experiences: dict[str, Experience],
    skills: dict[str, Skill],
    courses: dict[str, Course],
) -> PDFData:
    logging.debug(f"Processing resume for {resume.name}")

    resume_data = {
        "profile": profile.model_dump(),
        "summary": resume.summary,
        "experiences": [],
        "skills": [],
        "courses": [],
    }

    def parse_array(field_name, data):
        for item in getattr(resume, field_name, []):
            item_data = data.get(item)
            if item_data:
                resume_data[field_name].append(item_data)

    parse_array("experiences", experiences)
    parse_array("skills", skills)
    parse_array("courses", courses)

    return PDFData(**resume_data)


def generate_pdf(name: str, data: PDFData):
    logging.debug(f"Generating PDF for {name} with resume data: {data}")

    # Generate HTML for experiences
    html_experiences = ""
    for experience in data.experiences:
        html_experiences += html_experience_template.render(**experience.model_dump())

    # Generate HTML for courses
    html_courses = ""
    for course in data.courses:
        html_courses += html_course_template.render(**course.model_dump())

    # Generate HTML for skills
    html_skills_languages = ""
    html_skills_frameworks = ""
    html_skills_platforms = ""
    for skill in data.skills:
        if skill.type == "languages":
            html_skills_languages += f"<li>{skill.name}</li>"
        elif skill.type == "platforms":
            html_skills_platforms += f"<li>{skill.name}</li>"
        elif skill.type == "frameworks":
            html_skills_frameworks += f"<li>{skill.name}</li>"

    # Generate Final Resume
    html_final_resume = html_resume_template.render(
        profile=data.profile,
        summary=data.summary,
        skills={
            "languages": html_skills_languages,
            "frameworks": html_skills_frameworks,
            "platforms": html_skills_platforms,
        },
        experiences=html_experiences,
        courses=html_courses,
    )

    # Save HTML code to a file
    os.makedirs("output", exist_ok=True)
    with open(f"output/{name}.html", "w") as file:
        file.write(html_final_resume)


if __name__ == "__main__":
    main()

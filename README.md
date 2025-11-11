## CV Generator

Generate clean, printable resumes as HTML that can either be print or convert into a PDF.

This script reads your resume data from `config.json`, renders reusable HTML partials for experience and courses, and produces one or more complete resume files under `output/`. It’s lightweight, and easy to customize.

## Requirements

- Python 3.12+
- Dependencies:
  - jinja2
  - pydantic[email]
  - pydantic-settings
  - python-dotenv

The project uses a `pyproject.toml` and doesn’t require installation as a package. You can install dependencies directly.

## Setup

1. Clone and enter the project directory

```bash
git clone https://github.com/<your-username>/cv-generator.git
cd cv-generator
```

2. Create a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```bash
pip install "jinja2" "pydantic[email]" "pydantic-settings" "python-dotenv"
```

4. Create your configuration

- Copy the sample file and edit it with your information:

```bash
cp config.sample.json config.json
```

### Configuration format

`config.json` is structured with a reusable data dictionary and a list of resumes to generate. Keys used in `resumes[*].experiences`, `resumes[*].skills`, and `resumes[*].courses` reference the items defined under the top-level `experiences`, `skills`, and `courses` maps.

Required top-level sections:

- `profile`
  - `full_name` (string)
  - `email` (email string)
  - `linkedin` (string, your LinkedIn handle without the leading URL)
  - `address` (string)
- `experiences`: object map of experience entries
  - Each entry: `position`, `company`, `start_date`, `end_date`
  - Optional: `description`, `location`
- `skills`: object map of skill entries
  - Each entry: `name`
  - Optional: `type` one of `languages`, `frameworks`, `platforms` (controls where the skill appears)
- `courses`: object map of course entries
  - Each entry: `name`, `institution`
  - Optional: `certificate_url`, `completed_at`
- `resumes`: array of resume definitions to generate
  - Each resume: `name` (output file name), `summary` (string)
  - Optional arrays referencing keys: `experiences`, `skills`, `courses`

Example (shortened):

```json
{
  "profile": {
    "full_name": "John Doe",
    "email": "john.doe@example.com",
    "linkedin": "johndoe",
    "address": "London, United Kingdom"
  },
  "resumes": [
    {
      "name": "Sample Resume",
      "summary": "This is a sample profile summary.",
      "experiences": ["software_engineer_company_a"],
      "skills": ["python_skill", "next_js_skill"],
      "courses": ["machine_learning_course"]
    }
  ],
  "experiences": {
    "software_engineer_company_a": {
      "position": "Software Engineer",
      "company": "Company A",
      "start_date": "Apr, 2023",
      "end_date": "Present"
    }
  },
  "skills": {
    "python_skill": { "name": "Python", "type": "languages" },
    "next_js_skill": { "name": "NextJS", "type": "frameworks" }
  },
  "courses": {
    "machine_learning_course": {
      "name": "Machine Learning",
      "institution": "Coursera",
      "completed_at": "2021"
    }
  }
}
```

## Using and customizing the HTML templates

Templates live under `templates/` and are standard Jinja2 templates:

- `templates/resume.html` – overall layout; receives:
  - `profile` (object with `full_name`, `email`, `linkedin`, `address`)
  - `summary` (string)
  - `skills` (object with pre-rendered HTML lists for `languages`, `frameworks`, `platforms`)
  - `experiences` (pre-rendered HTML block)
  - `courses` (pre-rendered HTML block)
- `templates/experience.html` – rendered once per experience; fields: `company`, `position`, `start_date`, `end_date`, `location`, `description`
- `templates/course.html` – rendered once per course; fields: `name`, `institution`, `completed_at`, `certificate_url`

Notes:

- Skills are grouped into three columns based on `skill.type` (`languages`, `frameworks`, `platforms`).
- You can freely change fonts, spacing, or structure in `resume.html` to match your preferred style.
- The script generates HTML output; to convert to PDF, open the generated file in your browser and use “Print → Save as PDF”.

## Run

From the project root (where `config.json` and `templates/` are located):

```bash
python -m cv_generator.main
```

Outputs: one HTML file per resume under `output/`, named `<resume-name>.html`. For example:

- `output/Sample Resume.html`
- `output/Sample Resume 2.html`

## License

This project is licensed under the MIT License. See `LICENSE` for details.

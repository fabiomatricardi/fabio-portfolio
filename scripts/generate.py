import os
import re
import sys

import yaml
import markdown
from jinja2 import Environment, FileSystemLoader

CONTENT_DIR = "content"
TEMPLATE_DIR = "templates"
OUTPUT_DIR = "dist"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "index.html")


def parse_md(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)", content, re.DOTALL)
    if match:
        front_matter = yaml.safe_load(match.group(1)) or {}
        body = match.group(2)
    else:
        front_matter = {}
        body = content

    html_body = markdown.markdown(
        body, extensions=["fenced_code", "codehilite", "sane_lists"]
    )
    return front_matter, html_body


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    bio_data, bio_body = parse_md(os.path.join(CONTENT_DIR, "bio.md"))
    experiences_data, _ = parse_md(os.path.join(CONTENT_DIR, "experiences.md"))
    education_data, _ = parse_md(os.path.join(CONTENT_DIR, "education.md"))
    skills_data, _ = parse_md(os.path.join(CONTENT_DIR, "skills.md"))
    portfolio_data, _ = parse_md(os.path.join(CONTENT_DIR, "portfolio.md"))

    context = {
        "bio": {**bio_data, "body": bio_body},
        "experiences": experiences_data.get("items", []),
        "education": education_data.get("items", []),
        "skills": skills_data.get("categories", []),
        "portfolio": portfolio_data.get("cards", []),
    }

    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    template = env.get_template("base.html")
    html = template.render(**context)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Generated {OUTPUT_FILE} successfully.")


if __name__ == "__main__":
    main()

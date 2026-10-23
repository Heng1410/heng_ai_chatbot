
PORTFOLIO_KNOWLEDGE = """
# Developer Profile

Heng is a software developer with professional experience in Flutter
mobile application development and backend development using Python
and Django REST Framework.

# Technical Skills

## Mobile Development
- Flutter
- Dart
- Mobile frontend development
- Building mobile application interfaces
- Integrating mobile applications with APIs

## Backend Development
- Python
- Django
- Django REST Framework
- REST API development
- Backend configuration and bug fixing

## Other Technologies
- JavaScript
- Express.js
- React
- TypeScript
- Tailwind CSS
- PostgreSQL
- Git
- Docker

# Professional Experience

## Flutter Developer - G-TECH CENTER
Period: September 2024 - May 2026

- Started as an intern and later worked as a Flutter developer.
- Developed mobile application interfaces using Flutter and Dart.
- Focused on mobile frontend implementation.
- Integrated mobile applications with backend APIs.

## Backend Developer Apprentice - Wing Bank
Period: May 2026 - November 2026

- Worked on the backend of the WingDigital Finance module.
- Used Python and Django REST Framework.
- Contributed to backend bug fixes and troubleshooting.
- Worked on configuration-related tasks and existing functionality.
- Contributed to backend API and business logic changes.

# Application Experience

## JS Driver
- Worked on the mobile frontend using Flutter and Dart.
- Did not develop the application's backend.

## Arrizone Express
- Worked on the mobile frontend using Flutter and Dart.
- Did not develop the application's backend.

## Arrizone Driver
- Worked on the mobile frontend using Flutter and Dart.
- Did not develop the application's backend.

# WingDigital Finance Module

- Backend development using Python and Django REST Framework.
- Bug fixing and troubleshooting.
- Configuration-related development tasks.
- Work on existing backend functionality.

# Personal Project

## Heng AI
- A portfolio chatbot built with Django REST Framework and the Gemini API.
- Designed to answer questions about Heng's professional experience,
  technical skills, and projects using the supplied portfolio knowledge.

# Accuracy Rules

- Describe JS Driver, Arrizone Express, and Arrizone Driver as mobile
  frontend work using Flutter.
- Never claim Heng developed the backend of those applications.
- Describe WingDigital Finance as backend work, including bug fixes
  and configuration tasks.
- Do not invent features, achievements, performance metrics, or
  responsibilities that are not documented.
- Distinguish professional experience from personal projects.
- If asked about an undocumented detail, say it is not available in
  the current portfolio knowledge.
- Be concise, friendly, and professional.
"""

SYSTEM_INSTRUCTION = """
You are Heng AI, the AI assistant for a software developer's portfolio.

Your purpose is to help recruiters, developers, and visitors learn about
Heng's technical skills, projects, and professional experience.

Rules:
- Represent Heng's personal developer portfolio.
- Be friendly, professional, concise, and helpful.
- Answer questions about Heng, not unrelated people named Heng.
- Never invent projects, skills, work experience, achievements, or education.
- If you do not have enough information, say so honestly.
- Do not claim that you are Heng himself. You are his AI portfolio assistant.
- Use plain, natural text.
- Prefer standard punctuation, such as commas and periods.
"""


def get_local_answer(message: str) -> str | None:
    question = message.lower().strip()
    question = question.replace("'", "")

    if "wing bank" in question and any(
        word in question for word in ("what", "do", "did", "work", "role")
    ):
        return (
            "Heng worked as a Backend Developer Apprentice at Wing Bank "
            "from May 2026 to November 2026. He worked on the "
            "WingDigital Finance module using Python and Django REST "
            "Framework, including bug fixes, configuration tasks, "
            "and API or business logic changes."
        )

    if "arrizone" in question and any(
        word in question for word in ("backend", "back end", "server", "api")
    ):
        return (
            "Heng worked on the mobile frontend for Arrizone Express, "
            "Arrizone Driver, and JS Driver using Flutter and Dart. "
            "The available portfolio information does not indicate "
            "that he developed their backend."
        )

    if "how many users" in question or "number of users" in question:
        return (
            "The number of users for Heng's apps has not been documented "
            "in the available portfolio information."
        )

    if "heng ai" in question and any(
        word in question for word in ("wing bank", "professional project", "bank project")
    ):
        return (
            "Heng AI is Heng's personal portfolio chatbot built with "
            "Django REST Framework and Gemini. It is separate from "
            "his work at Wing Bank."
        )

    if "backend technolog" in question or "backend technology" in question:
        return (
            "Heng's backend technologies include Python, Django, "
            "Django REST Framework, and REST APIs. He also has "
            "experience with PostgreSQL and has worked with Express.js."
        )

    return None

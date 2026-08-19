import re


def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    emails = re.findall(pattern, text)

    if emails:
        return emails[0]

    return "Not found"


def extract_phone(text):

    pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    phones = re.findall(pattern, text)

    if phones:
        return phones[0]

    return "Not found"


def extract_name(text):

    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if not line:
            continue

        if "@" in line:
            continue

        if any(char.isdigit() for char in line):
            continue

        words = line.split()

        if 2 <= len(words) <= 4:

            return line.title()

    return "Not found"


def extract_education(text):

    education_keywords = [
        "B.Tech",
        "B.E",
        "Bachelor of Technology",
        "Bachelor of Engineering",
        "M.Tech",
        "M.E",
        "Master of Technology",
        "MCA",
        "BCA",
        "MBA",
        "B.Sc",
        "M.Sc",
        "B.Com",
        "M.Com"
    ]

    found = []

    text_lower = text.lower()

    for education in education_keywords:

        if education.lower() in text_lower:
            found.append(education)

    return list(set(found))


def extract_experience(text):

    pattern = r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)"

    matches = re.findall(
        pattern,
        text.lower()
    )

    if matches:

        years = []

        for match in matches:

            years.append(
                float(match)
            )

        maximum = max(years)

        return maximum

    return 0.0
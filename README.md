# 🤖 AI Resume Screening & Smart Candidate Ranking System

> An AI-powered resume screening and candidate ranking system that uses Natural Language Processing (NLP), semantic similarity, skill matching, experience analysis, education verification, and weighted scoring to assist recruiters in shortlisting candidates.

---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Problem Statement](#-problem-statement)
3. [Proposed Solution](#-proposed-solution)
4. [Project Objectives](#-project-objectives)
5. [Key Features](#-key-features)
6. [How the System Works](#-how-the-system-works)
7. [System Workflow](#-system-workflow)
8. [System Architecture](#-system-architecture)
9. [Technologies Used](#-technologies-used)
10. [AI and ML Concepts Used](#-ai-and-ml-concepts-used)
11. [Project Structure](#-project-structure)
12. [File-by-File Explanation](#-file-by-file-explanation)
13. [Scoring Methodology](#-scoring-methodology)
14. [Semantic Similarity](#-semantic-similarity)
15. [Skill Matching](#-skill-matching)
16. [Candidate Ranking](#-candidate-ranking)
17. [Recommendation System](#-recommendation-system)
18. [Application Interface](#-application-interface)
19. [Installation](#-installation)
20. [Running the Project](#-running-the-project)
21. [How to Use the Application](#-how-to-use-the-application)
22. [Example Job Description](#-example-job-description)
23. [Example Required Skills](#-example-required-skills)
24. [Example Output](#-example-output)
25. [Understanding the Final Score](#-understanding-the-final-score)
26. [Sample Candidate Analysis](#-sample-candidate-analysis)
27. [Advantages](#-advantages)
28. [Limitations](#-limitations)
29. [Future Enhancements](#-future-enhancements)
30. [Testing](#-testing)
31. [Troubleshooting](#-troubleshooting)
32. [Security and Privacy](#-security-and-privacy)
33. [Ethical Considerations](#-ethical-considerations)
34. [Learning Outcomes](#-learning-outcomes)
35. [Use Cases](#-use-cases)
36. [Project Scope](#-project-scope)
37. [Viva Questions and Answers](#-viva-questions-and-answers)
38. [Conclusion](#-conclusion)
39. [Author](#-author)
40. [License](#-license)

---

# 📖 Project Overview

The **AI Resume Screening & Smart Candidate Ranking System** is an AI-assisted web application designed to automate the initial stage of the recruitment process.

Recruiters often receive hundreds of resumes for a single job position. Manually reading and comparing every resume can consume a significant amount of time.

This project provides a solution by automatically analyzing uploaded resumes and comparing them against a given job description.

The system extracts useful information from resumes, identifies technical skills, analyzes experience and education, and measures the semantic similarity between the candidate's resume and the job description.

After processing the information, the system calculates a final weighted score and ranks all candidates.

---

# ❗ Problem Statement

Traditional resume screening has several challenges:

- Large numbers of resumes need to be reviewed.
- Manual screening takes considerable time.
- Recruiters may overlook suitable candidates.
- Comparing candidates consistently can be difficult.
- Searching for required technical skills manually is inefficient.
- Different candidates may use different terms for similar skills.
- A simple keyword search cannot always understand the meaning of text.

For example, a job description may require:

```text
Machine Learning

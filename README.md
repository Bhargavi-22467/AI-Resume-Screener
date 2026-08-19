# 🤖 AI Resume Screening & Smart Ranking System

An AI-powered resume screening and candidate ranking system built using Python, NLP, Machine Learning, and Streamlit.

The system analyzes multiple PDF resumes against a given job description and ranks candidates based on technical skills, semantic similarity, work experience, and educational qualifications.

---

## 📌 Project Overview

Recruiters often need to analyze a large number of resumes for a single job opening. Manually reviewing every resume can be time-consuming and inefficient.

This project provides an AI-assisted solution that automatically:

- Extracts text from PDF resumes
- Extracts candidate information
- Identifies technical skills
- Handles common skill aliases
- Calculates work experience
- Checks educational qualifications
- Calculates semantic similarity between the resume and job description
- Generates a weighted candidate score
- Ranks candidates
- Shows matched and missing skills
- Provides candidate filtering
- Generates a downloadable screening report

The system is designed as an **AI-assisted screening tool** and not as an autonomous hiring decision system.

---

# 🎯 Objectives

The main objectives of this project are:

1. Automate the initial resume screening process.
2. Reduce the time required for manual resume comparison.
3. Extract useful information from PDF resumes.
4. Compare resumes with job descriptions using NLP.
5. Identify matching and missing technical skills.
6. Use semantic similarity to understand related text.
7. Calculate a weighted candidate score.
8. Rank candidates based on their suitability.
9. Provide an easy-to-use web interface.
10. Export the screening results as a CSV report.

---

# ✨ Features

## 📄 Resume Upload

Upload multiple PDF resumes simultaneously.

## 📝 Job Description Input

Enter:

- Job title
- Job description
- Required skills
- Minimum experience
- Required education

## 🔍 Resume Text Extraction

The system extracts text from uploaded PDF resumes using PyPDF2.

## 🧠 Skill Extraction

The system identifies technical skills such as:

- Python
- Java
- SQL
- Machine Learning
- Deep Learning
- NLP
- Computer Vision
- Pandas
- NumPy
- Scikit-learn
- TensorFlow
- PyTorch
- Git
- GitHub
- Docker
- AWS
- Azure
- React
- Flask
- Django
- FastAPI
- Streamlit
- Power BI
- Tableau

## 🔄 Skill Alias Matching

The system recognizes common aliases.

Examples:

```text
ML → Machine Learning

NLP → Natural Language Processing

sklearn → Scikit-learn

ReactJS → React

PowerBI → Power BI

AWS → Amazon Web Services
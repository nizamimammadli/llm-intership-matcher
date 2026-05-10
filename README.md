# LLM-Based Internship Job Matching and Recommendation System

## Project Overview

This project is developed for the Introduction to Large Language Models course. The aim of the project is to build an explainable internship matching system for university students in Türkiye.

The system compares student profiles with internship/job postings and generates a match score, suitability level, matched skills, missing skills, and a short explanation.

The project compares two approaches:

1. A keyword-based baseline matcher
2. An LLM-based matcher using the Gemini API

## Selected Track

Track 1: Novel Idea

## Problem Statement

University students often struggle to find suitable internships because job descriptions are long, inconsistent, and sometimes written using mixed Turkish and English terminology. Traditional keyword-based matching systems may fail when the same skill is expressed in different ways.

This project investigates how a Large Language Model can be used to perform semantic matching between student profiles and internship postings.

## Features

- Student profile analysis
- Internship/job posting analysis
- Keyword-based baseline matching
- LLM-based semantic matching
- Explainable JSON output
- Evaluation using accuracy, precision, recall, and F1-score

## Project Structure

```text
llm-internship-matcher/
│
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
│
├── data/
│   ├── students.json
│   ├── jobs.json
│   └── labels.json
│
├── src/
│   ├── baseline_matcher.py
│   ├── gemini_matcher.py
│   ├── evaluator.py
│   └── main.py
│
└── results/
    └── sample_results.json



    The system takes two inputs: a student profile and an internship posting. The student profile represents the candidate’s skills, projects, education level, and preferences. The job posting represents the company’s requirements, location, work mode, and description.



    In the preprocessing stage, the system loads the JSON dataset and normalizes skill names. This makes the comparison more consistent and reduces simple formatting issues such as uppercase/lowercase differences.


    Student skills ∩ Job required skills



    As a baseline, I implemented a keyword-based matcher. It calculates the overlap between the student’s skills and the required job skills. This baseline is simple and interpretable, but it cannot understand semantic similarity or Turkish-English variations.
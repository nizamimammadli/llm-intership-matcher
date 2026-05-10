import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


def build_prompt(student, job):
    return f"""
You are an expert internship matching assistant.

Your task is to compare a university student's profile with an internship/job posting.
You must consider:
- Technical skill match
- Semantic similarity between skills and job requirements
- Turkish-English terminology differences
- Student projects and potential
- Location and work mode preferences
- Missing skills

Return only valid JSON in the following format:

{{
  "match_score": 0,
  "suitability": "Good Match / Medium Match / Poor Match",
  "matched_skills": [],
  "missing_skills": [],
  "explanation": ""
}}

Student Profile:
{json.dumps(student, indent=2, ensure_ascii=False)}

Job Posting:
{json.dumps(job, indent=2, ensure_ascii=False)}
"""


def llm_match(student, job):
    if not GEMINI_API_KEY:
        return {
            "match_score": 0,
            "suitability": "Poor Match",
            "matched_skills": [],
            "missing_skills": [],
            "explanation": "Gemini API key is missing. Please create a .env file using .env.example."
        }

    model = genai.GenerativeModel(GEMINI_MODEL)
    prompt = build_prompt(student, job)

    response = model.generate_content(prompt)

    text = response.text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {
            "match_score": 0,
            "suitability": "Poor Match",
            "matched_skills": [],
            "missing_skills": [],
            "explanation": "The model did not return valid JSON.",
            "raw_response": text
        }
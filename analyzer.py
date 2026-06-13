"""Google Gemini integration for resume analysis.

This file loads the Gemini API key from `.env`, sends resume text to Gemini,
and normalizes the model response into fields the app can display.
"""

from __future__ import annotations

import json
import os
import re

from dotenv import load_dotenv
import google.generativeai as genai

from prompts import RESUME_ANALYSIS_PROMPT


load_dotenv()


def _extract_json(text: str) -> dict[str, str]:
    """Parse Gemini JSON output, including responses wrapped in code fences."""
    cleaned = text.strip()
    fenced_match = re.search(r"```(?:json)?\s*(.*?)```", cleaned, flags=re.DOTALL)
    if fenced_match:
        cleaned = fenced_match.group(1).strip()

    return json.loads(cleaned)


def analyze_resume(resume_text: str) -> dict[str, str]:
    """Analyze resume text with Gemini and return structured feedback."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Missing GOOGLE_API_KEY. Add it to your .env file.")

    genai.configure(api_key=api_key)
    model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    model = genai.GenerativeModel(model_name)

    prompt = RESUME_ANALYSIS_PROMPT.format(resume_text=resume_text[:30000])
    response = model.generate_content(prompt)

    print("=" * 50)
    print("MODEL:", model_name)
    print("RAW RESPONSE:")
    print(response.text)
    print("=" * 50)
    
    # 🌟 ERROR FIX YAHAN HAI: 
    # Hardcoded dictionary ke bajaye aapke banaye huye '_extract_json' function ko call kiya
    try:
        parsed_dictionary = _extract_json(response.text)
        return parsed_dictionary
    except Exception as error:
        # Fallback agar JSON extract fail ho jaye toh safe data return karein
        print(f"JSON Parsing failed internally: {error}")
        return {
            "professional_summary": response.text,
            "technical_skills": "Error splitting structure dynamically.",
            "strengths": "Failed parsing block.",
            "weaknesses": "",
            "improvement_suggestions": ""
        }

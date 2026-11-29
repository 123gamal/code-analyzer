import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set in .env file.")


GEMINI_API = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"


def build_prompt(code: str) -> str:
    """Build the prompt for code review"""
    return f"""You are an expert code reviewer. Analyze this code and find issues.

CODE:
{code}

Return ONLY a JSON object with this structure (no markdown, no extra text):
{{
  "issues": [
    {{"problem": "description", "line": 1, "solution": "fix"}}
  ]
}}

Find bugs, logic errors, syntax issues, unclear names, missing returns, performance issues.
If no issues found: {{"issues": []}}

JSON:"""


def call_gemini(prompt_text: str) -> str:
    """Call Google Gemini API"""
    # Add API key as query parameter
    url = f"{GEMINI_API}?key={GEMINI_API_KEY}"

    payload = {
        "contents": [{"parts": [{"text": prompt_text}]}],
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 1500
        }
    }

    try:
        print(f"Calling Gemini API...")
        resp = requests.post(url, json=payload, timeout=60)

        # Debug output
        print(f"Status Code: {resp.status_code}")

        if resp.status_code != 200:
            print(f"Response: {resp.text[:500]}")

        resp.raise_for_status()
        data = resp.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]

    except requests.exceptions.HTTPError as e:
        error_msg = f"HTTP {e.response.status_code}: {e.response.text[:500]}"
        raise RuntimeError(f"Gemini API error: {error_msg}")
    except Exception as e:
        raise RuntimeError(f"Gemini API error: {str(e)}")


def review_code(code: str) -> dict:
    """Main function to review code"""
    try:
        prompt = build_prompt(code)
        raw = call_gemini(prompt)

        print("\n===== RAW MODEL OUTPUT =====")
        print(raw[:500])
        print("===========================\n")

        # Clean response
        raw = raw.replace("```json", "").replace("```", "").strip()

        # Parse JSON
        import re
        match = re.search(r'\{[\s\S]*"issues"[\s\S]*\}', raw)
        if match:
            parsed = json.loads(match.group(0))
            if "issues" in parsed:
                return parsed

        return {"issues": [], "raw_output": raw[:1000], "error": "Failed to parse JSON"}
    except RuntimeError as e:
        return {"issues": [], "error": str(e)}
    except Exception as e:
        return {"issues": [], "error": f"Unexpected error: {str(e)}"}


if __name__ == "__main__":
    # Test code
    test_code = """def calc(a, b)
    result = a + b
    # missing return
x = 10
x = 20
print(calc(2, 3))"""

    result = review_code(test_code)
    print(json.dumps(result, indent=2))
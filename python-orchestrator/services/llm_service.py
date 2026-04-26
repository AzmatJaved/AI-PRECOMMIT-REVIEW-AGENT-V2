import os
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)
def review_code(code):

    prompt = f"""
    You are a senior code reviewer.

    Analyze the following code for:
    - Security issues
    - Code quality
    - Best practices

    Code:
    {code}

    Respond in JSON:
    {{
      "block": true/false,
      "message": "explanation"
    }}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    ) 
    content = response.choices[0].message.content
    print("Raw LLM Response:", content)  # Debugging line
    # Remove markdown code fences
    cleaned = re.sub(r"```json|```", "", content).strip()
    try:
        import json
        return json.loads(cleaned)
    except json.JSONDecodeError:   # This makes your reviewer smarter and less noisy.
        return {
            "block": False,
            "message": content
        }
    
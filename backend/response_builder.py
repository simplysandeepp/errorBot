import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def build_response(detected_errors, retrieved_context, user_code, user_question):
    """
    Constructs the final explanation using Groq API.
    """
    # 1. Prepare the context for the LLM
    context_str = ""
    if retrieved_context:
        context_str = "Relevant Knowledge Base entries:\n"
        for item in retrieved_context:
            context_str += f"- Error: {item['error']}\n  Explanation: {item['explanation']}\n  Fix: {item['fix']}\n"

    heuristic_str = ""
    if detected_errors.get("errors"):
        heuristic_str = "Heuristic-detected potential issues:\n"
        for err in detected_errors["errors"]:
            heuristic_str += f"- {err['type']} at line {err['line']}: {err['message']}\n"

    prompt = f"""
You are errorBot, a professional AI code reviewer.

CODE ANALYSIS STEPS:
1. IDENTIFY the programming language.
2. ANALYZE the logic and syntax of the provided code below.
3. IDENTIFY real errors (syntax, runtime, or logical) only if they actually exist.
4. GROUND your answer in the code. Cite specific variables or line numbers.
5. NO HALLUCINATION: If the code is correct, do NOT report any errors.

User Code:
```{detected_errors.get('language', 'code')}
{user_code}
```

User Question: {user_question}

{heuristic_str}

{context_str}

INSTRUCTIONS:
- Use simple language and pointers.
- If errors exist, explain: Problem, Why, Fix, and Tip.
- **IMPORTANT**: If NO errors are found, simply say: "No errors found! Your code looks solid. Keep coding 🚀🔥✨" 

Analysis:
"""

    try:
        # Check if API key is present
        if not os.environ.get("GROQ_API_KEY"):
            return _fallback_response(detected_errors, retrieved_context)

        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are errorBot, a helpful and premium AI debugging assistant.",
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama3-8b-8192",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"Groq API Error: {e}")
        return _fallback_response(detected_errors, retrieved_context)

def _fallback_response(detected_errors, retrieved_context):
    """
    Fallback structured response if Groq fails or key is missing.
    """
    response_parts = []
    
    lang = detected_errors.get("language", "unknown")
    response_parts.append(f"Analysis for {lang.capitalize()}")
    
    if detected_errors.get("errors"):
        response_parts.append("Potential Issues:")
        for err in detected_errors["errors"]:
            response_parts.append(f"- {err['type']} (Line {err['line']}): {err['message']}")
    
    if retrieved_context:
        response_parts.append("Relevant Matches:")
        for item in retrieved_context:
            response_parts.append(f"- Problem: {item['error']}")
            response_parts.append(f"- Why: {item['explanation']}")
            response_parts.append(f"- Fix: {item['fix']}")
            response_parts.append("---")
            
    if not detected_errors.get("errors") and not retrieved_context:
        response_parts.append("### No errors found! 🎉\n\nYour code looks solid. Keep up the great work! 🚀🔥✨")

    return "\n\n".join(response_parts)

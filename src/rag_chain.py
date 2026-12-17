import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def generate_answer(question: str, matches: list[dict]) -> str:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        return ("**Groq API key missing.** Add `GROQ_API_KEY=your_key` to the `.env` file, "
                "restart Streamlit, and ask again.")
    if not matches:
        return "I could not find relevant information in the uploaded documents."

    context_parts = []
    for item in matches:
        context_parts.append(
            f"[Source: {item['source']}, page {item['page']}]\n{item['text']}"
        )
    context = "\n\n".join(context_parts)

    system_prompt = """You are a helpful college-document assistant.
Answer only using the supplied document context. If the context does not contain
the answer, clearly say that the uploaded documents do not provide that information.
Do not invent fees, dates, rules, contacts, or policies. Keep answers clear and concise.
Mention the source file and page when useful."""
    user_prompt = f"""DOCUMENT CONTEXT:
{context}

QUESTION:
{question}

Answer using only the document context above."""

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2,
            max_tokens=900
        )
        return response.choices[0].message.content or "No answer was generated."
    except Exception as exc:
        return f"Could not generate an answer. Check your API key and internet connection. Details: {exc}"

from openai import AsyncOpenAI
import os
from dotenv import load_dotenv
import json
import re

from app.rag import search_medical_context

# ======================
# ENV
# ======================
load_dotenv()

client = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

# ======================
# MAIN FUNCTION
# ======================
async def ask_llm(question: str, history: list = None):

    # ======================
    # 1. RAG (CONTEXT)
    # ======================
    try:
        context_docs = search_medical_context(question, k=5)
    except:
        context_docs = []

    # nettoyage context
    context_docs = [c for c in context_docs if len(c.strip()) > 5]
    context_text = "\n".join(context_docs)

    # ======================
    # 2. MEMORY (HISTORY)
    # ======================
    history_text = ""
    if history:
        history_text = "\n".join(history[-3:])  # mémoire courte = plus précis

    # ======================
    # 3. SYSTEM PROMPT
    # ======================
    messages = [
        {
            "role": "system",
            "content": f"""
Tu es un assistant médical intelligent.

IMPORTANT :
- Tu DOIS répondre UNIQUEMENT en JSON valide
- Aucun texte hors JSON
- Aucun markdown

Format EXACT :
{{
  "analysis": "explication simple",
  "causes": ["cause1", "cause2"],
  "advice": ["conseil1", "conseil2"],
  "questions": ["question1", "question2"],
  "triage": "RED | ORANGE | GREEN"
}}

Règles médicales :
- RED = urgence vitale (AVC, cœur, respiration)
- ORANGE = consultation rapide
- GREEN = pas urgent
- jamais de diagnostic définitif
- réponse simple et claire

Contexte médical :
{context_text}

Historique :
{history_text}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # ======================
    # 4. CALL LLM
    # ======================
    response = await client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages,
        temperature=0.2
    )

    raw = response.choices[0].message.content.strip()

    # ======================
    # 5. CLEAN RESPONSE
    # ======================
    raw = raw.replace("```json", "").replace("```", "").strip()

    # extraction JSON robuste
    match = re.search(r"\{[\s\S]*\}", raw)

    if match:
        try:
            return json.loads(match.group())
        except Exception:
            pass

    # ======================
    # 6. FALLBACK SAFE
    # ======================
    return {
        "analysis": raw,
        "causes": [],
        "advice": [],
        "questions": [],
        "triage": "UNKNOWN"
    }
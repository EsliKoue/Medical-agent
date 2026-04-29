from fastapi import FastAPI
from app.model import ask_llm
from app.memory import get_history, add_to_history

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Medical AI running"}

@app.get("/ask")
async def ask(question: str, patient_id: str = "default"):

    try:
        history = get_history(patient_id)

        result = await ask_llm(question, history)

        # sauvegarde mémoire SAFE
        add_to_history(patient_id, question)
        add_to_history(patient_id, str(result))

        return result

    except Exception as e:

        return {
            "analysis": "Erreur serveur interne",
            "causes": [],
            "advice": ["Réessayez ou vérifiez le serveur"],
            "questions": [],
            "triage": "UNKNOWN"
        }
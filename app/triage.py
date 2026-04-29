import re

# mots-clés d'urgence (simplifié mais efficace pour portfolio)
EMERGENCY_KEYWORDS = [
    "douleur poitrine",
    "oppression thoracique",
    "perte de conscience",
    "paralysie",
    "difficulté à respirer",
    "essoufflement sévère",
    "AVC",
    "visage asymétrique",
    "bras engourdi",
    "crise cardiaque",
    "saignement important"
]

def detect_emergency(text: str):
    text = text.lower()

    if "douleur poitrine" in text or "ne respire pas" in text:
        return {"level": "RED", "message": "🚨 Urgence vitale"}

    if "très mal" in text or "douleur intense" in text:
        return {"level": "ORANGE", "message": "⚠️ Consulter rapidement"}

    return {"level": "GREEN", "message": "✅ Pas urgent"}
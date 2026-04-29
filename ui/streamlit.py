import streamlit as st
import requests

st.set_page_config(page_title="Medical AI", page_icon="🏥")

st.title("🏥 Medical AI Assistant")
st.caption("Assistant médical intelligent (niveau 3)")

API_URL = "http://127.0.0.1:8001/ask"

# 🧠 mémoire UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# 📜 afficher historique chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 💬 input utilisateur
user_input = st.chat_input("Décris tes symptômes...")

if user_input:

    # ajouter user
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # 🔥 appel API sécurisé
    try:
        res = requests.get(
            API_URL,
            params={"question": user_input},
            timeout=10
        )

        if res.status_code != 200:
            raise Exception("API error")

        data = res.json()

    except Exception:
        data = {
            "analysis": "⚠️ Erreur serveur",
            "causes": [],
            "advice": [],
            "questions": [],
            "triage": "UNKNOWN"
        }

    # 🧠 extraction safe
    analysis = data.get("analysis", "Aucune réponse")
    causes = data.get("causes", [])
    advice = data.get("advice", [])
    questions = data.get("questions", [])
    triage = data.get("triage", "UNKNOWN")

    # 🤖 affichage assistant
    with st.chat_message("assistant"):

        st.markdown("### 🧠 Analyse")
        st.write(analysis)

        if causes:
            st.markdown("### 💡 Causes possibles")
            for c in causes:
                st.write(f"- {c}")

        if advice:
            st.markdown("### 💊 Conseils")
            for a in advice:
                st.write(f"- {a}")

        if questions:
            st.markdown("### ❓ Questions")
            for q in questions:
                st.write(f"- {q}")

        # 🚨 triage visuel
        st.markdown("### 🚨 Triage")

        if triage == "RED":
            st.error("🚨 URGENCE MÉDICALE")
        elif triage == "ORANGE":
            st.warning("⚠️ À surveiller")
        elif triage == "GREEN":
            st.success("✅ Pas urgent")
        else:
            st.info("ℹ️ Statut inconnu")

    # 💾 sauvegarde assistant
    st.session_state.messages.append({
        "role": "assistant",
        "content": analysis
    })
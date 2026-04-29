from typing import Dict, List

# Mémoire simple en RAM (on améliorera plus tard avec DB)
memory_store: Dict[str, List[str]] = {}

def get_history(patient_id: str):
    return memory_store.get(patient_id, [])

def add_to_history(patient_id: str, message: str):
    if patient_id not in memory_store:
        memory_store[patient_id] = []
    memory_store[patient_id].append(message)
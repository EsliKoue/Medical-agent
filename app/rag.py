from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# =========================
# 1. DOCUMENT
# =========================
DOCUMENT = """
Les maladies peuvent être classées en maladies infectieuses, chroniques, génétiques et environnementales.
Les maladies infectieuses sont causées par des micro-organismes comme les virus, bactéries, parasites ou champignons.
La grippe est une infection virale respiratoire causée par des virus influenza.
Les symptômes de la grippe incluent fièvre, fatigue, toux et douleurs musculaires.
Le repos et l’hydratation sont des mesures de soutien couramment recommandées pour la grippe.
Le paludisme est une maladie parasitaire transmise par les moustiques du genre Anopheles.
Les symptômes du paludisme incluent fièvre intermittente, frissons et maux de tête.
La prévention du paludisme repose sur les moustiquaires et les traitements préventifs dans certaines zones.
Les infections bactériennes peuvent être traitées par des antibiotiques prescrits par un professionnel de santé.
La résistance aux antibiotiques est un problème majeur de santé publique mondiale.
Les maladies chroniques évoluent lentement et persistent dans le temps.
Le diabète de type 2 est une maladie chronique liée à une mauvaise utilisation de l’insuline.
L’obésité est un facteur de risque important du diabète de type 2.
Une alimentation équilibrée aide à réduire le risque de diabète.
L’activité physique régulière améliore la sensibilité à l’insuline.
L’hypertension artérielle est une maladie chronique souvent silencieuse.
Elle augmente le risque d’accidents cardiovasculaires comme l’AVC.
Une alimentation pauvre en sel peut aider à contrôler la tension artérielle.
Le stress chronique peut contribuer à l’hypertension.
Le suivi médical régulier est essentiel pour les maladies chroniques.
Les maladies cardiovasculaires affectent le cœur et les vaisseaux sanguins.
L’athérosclérose est une accumulation de plaques dans les artères.
Elle peut conduire à des infarctus du myocarde.
Le tabagisme est un facteur de risque majeur des maladies cardiovasculaires.
L’arrêt du tabac réduit significativement les risques cardiaques.
Une alimentation riche en fibres protège le système cardiovasculaire.
Les AVC sont causés par une interruption du flux sanguin cérébral.
Les signes d’AVC incluent faiblesse soudaine et troubles de la parole.
Une prise en charge rapide d’un AVC améliore les chances de récupération.
Les maladies respiratoires affectent les poumons et les voies respiratoires.
L’asthme est une maladie inflammatoire chronique des bronches.
Les crises d’asthme peuvent être déclenchées par des allergènes ou le stress.
Les traitements de l’asthme incluent des inhalateurs bronchodilatateurs.
La bronchite peut être aiguë ou chronique selon sa durée.
Le tabagisme est la principale cause de bronchite chronique.
La BPCO est une maladie respiratoire progressive souvent liée au tabac.
Les infections pulmonaires peuvent être graves chez les personnes fragiles.
Les migraines sont des céphalées récurrentes souvent invalidantes.
Le stress peut déclencher des migraines.
L’épilepsie se caractérise par des crises convulsives.
Les maladies mentales affectent la pensée, l’humeur et le comportement.
La dépression est caractérisée par une tristesse persistante.
Les troubles anxieux provoquent une inquiétude excessive.
Le stress chronique peut aggraver les troubles psychologiques.
Les maladies génétiques sont causées par des anomalies de l’ADN.
La drépanocytose est une maladie génétique du sang.
Les maladies auto-immunes surviennent quand le système immunitaire attaque le corps.
Le lupus est une maladie auto-immune systémique.
Les maladies rénales affectent la filtration du sang.
L’insuffisance rénale peut être aiguë ou chronique.
Les maladies endocriniennes concernent les hormones.
Les troubles thyroïdiens affectent le métabolisme.
La prévention des maladies repose sur l’hygiène et la vaccination.
Une alimentation équilibrée réduit le risque de nombreuses pathologies.
Le dépistage précoce améliore le pronostic des maladies.
"""

# =========================
# 2. CHUNKING
# =========================
chunks = [c.strip() for c in DOCUMENT.split("\n") if c.strip()]

# =========================
# 3. EMBEDDINGS MODEL
# =========================
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

# =========================
# 4. FAISS INDEX
# =========================
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings))

# =========================
# 5. SEARCH FUNCTION
# =========================
def search_medical_context(query: str, k: int = 5):
    query_vec = model.encode([query])
    distances, indices = index.search(np.array(query_vec), k)

    results = [chunks[i] for i in indices[0]]
    return results
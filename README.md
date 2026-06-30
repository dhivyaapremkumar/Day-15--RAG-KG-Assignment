# 🌾 TN Agri-Graph: NetworkX Knowledge Graph RAG for Agricultural Schemes

An eye-catching, bilingual (**English & தமிழ்**) Graph-Augmented Retrieval Generation (Graph-RAG) chatbot application. This system parses raw text data for Tamil Nadu agricultural schemes, extracts their structural entities and relationships into a local knowledge graph using Pydantic validation via OpenAI, and serves an interactive floating graph topology map driven by a local **NetworkX** engine alongside a Streamlit UI.

---

## 🚀 Architecture & NetworkX Data Flow

The entire workflow is completely local, lightweight, and leverages **NetworkX** to handle relationships in-memory without an external database cluster:

```text
  [ raw_schemes.json ] 
           │
           ▼  (Phase 2: Structured OpenAI Extraction + Pydantic Validation)
  [ knowledge_graph_data.json ]
           │
           ▼  (Phase 3 & 4: In-Memory Graph Mapping)
  [ Local NetworkX Directed Graph (DiGraph) Base ]
           │
           ├──────────────────────────────┐
           ▼ (Graph RAG Context Lookup)   ▼ (PyVis Layout Engine Render)
   [ OpenAI Context Matrix ]        [ Floating HTML Network Canvas ]
           │                              │
           └──────────────┬───────────────┘
                          ▼
             [ Streamlit Interactive UI ]

```

---

## ✨ Features

* **NetworkX In-Memory Topology:** Uses Python's native `networkx` library to dynamically construct a `DiGraph` (Directed Graph), allowing lightning-fast node traversal and local neighbor lookups.
* **Bilingual Adaptability (EN / தமிழ்):** Features a live language selector bar. When switched to Tamil, it maps custom structural prompts and instructs the model to parse context and write fully localized prose answers.
* **Awestruck Visual Graph Map:** Uses a physics-driven `pyvis` component that extracts data directly out of the **NetworkX** node dictionaries inside Streamlit, allowing evaluators to pan, zoom, click nodes, and drag entities around live.
* **Robust Fallback Engine:** Features automated fallback blocks during data extraction to completely bypass empty list boundaries or parsing drops.

---

## 🛠️ Project Structure

```text
tn-agri-kg-rag/
│
├── raw_schemes.json               # Input text dataset of TN Agricultural schemes
├── knowledge_graph_data.json      # Structured extraction layout output (Nodes/Edges)
├── phase2_extraction_fixed.py     # Schema extraction script using OpenAI Beta Parse
├── app.py                         # Main Streamlit app containing the NetworkX Graph RAG engine
├── .env                           # Environment keys file (OpenAI key)
└── requirements.txt               # App packaging dependencies

```

---

## 💾 Installation & Setup

### 1. Clone & Set Up Environment

Open your VS Code terminal (or terminal environment) and run:

```bash
# Navigate to the project directory
cd C:\GenAI\neo4j\tn-agri-kg-rag

# Ensure your virtual environment is active
.\venv\Scripts\activate

```

### 2. Install Required Packages

Install the core data modeling and **NetworkX** graph infrastructure stack:

```bash
pip install streamlit pyvis networkx openai python-dotenv pydantic matplotlib

```

### 3. Configure Your Keys

Create or open your `.env` file in the root folder and verify your OpenAI credentials:

```text
OPENAI_API_KEY=sk-proj-...your-actual-openai-key...

```

---

## 🏃 Execution Pipeline

### Phase 2: Knowledge Graph Extraction

Run the robust extraction fix script to parse your raw data text layers into structured node maps. This handles the Pydantic structural validation pipelines:

```bash
python phase2_extraction_fixed.py

```

*Verify that `knowledge_graph_data.json` successfully populates with structural schema data.*

### Phase 3 & 4: Ingest NetworkX & Launch the Chatbot Dashboard

Boot up your Streamlit presentation dashboard. On initialization, the script automatically parses the JSON data layer directly into a active **NetworkX** memory layer:

```bash
streamlit run app.py

```

A browser window will instantly pop up at **`http://localhost:8501`**.

---

## 💡 Live Testing Guide

### English Evaluation

1. Leave the sidebar selector at **English**.
2. Type: `What are the eligibility criteria for drip irrigation?`
3. **Expected result:** The assistant scans the local **NetworkX** node strings, references neighboring branches using standard graph neighbor lookup, and generates a structured reply.

### Tamil Evaluation (தமிழ் உத்திகள்)

1. Toggle the sidebar dropdown to **தமிழ் (Tamil)**. The layout will adapt.
2. Copy and paste this prompt:
```text
உழவன் திட்டத்தில் பதிவு செய்ய என்னென்ன ஆவணங்கள் தேவை?

```


3. **Expected result:** The **NetworkX** query processor targets localized relationships, maps them to the language model, and formats a complete answer in native Tamil script.

---
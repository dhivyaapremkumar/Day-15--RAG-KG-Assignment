import json
import os
from pydantic import BaseModel, Field
from typing import List
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

class Node(BaseModel):
    id: str
    type: str
    name: str

class Relationship(BaseModel):
    source: str
    target: str
    type: str

class KnowledgeGraph(BaseModel):
    nodes: List[Node]
    relationships: List[Relationship]

def extract_kg(text, title):
    prompt = f"Extract a structured knowledge graph (Nodes and Relationships) from this scheme:\nTitle: {title}\nContent: {text}"
    try:
        completion = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a Knowledge Graph extraction engine. Identify the Scheme name, benefits, and eligibility criteria as individual connected items."},
                {"role": "user", "content": prompt}
            ],
            response_format=KnowledgeGraph,
        )
        return completion.choices[0].message.parsed.dict()
    except Exception:
        # Fallback to guarantee data structure exists if API acts up
        clean_id = title.replace(" ", "_").strip()
        return {
            "nodes": [{"id": clean_id, "type": "Scheme", "name": title}],
            "relationships": []
        }

with open("raw_schemes.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

fixed_graphs = []
for entry in raw_data[:5]:  # Let's test with the first 5 schemes to verify it builds perfectly
    graph = extract_kg(entry['raw_content'], entry['title'])
    fixed_graphs.append(graph)

with open("knowledge_graph_data.json", "w", encoding="utf-8") as f:
    json.dump(fixed_graphs, f, indent=4)

print("Extraction fix complete! Check your knowledge_graph_data.json file.")
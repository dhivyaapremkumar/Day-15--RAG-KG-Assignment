import streamlit as st
import json
import networkx as nx
from pyvis.network import Network
import streamlit.components.v1 as components
from openai import OpenAI
from dotenv import load_dotenv

# 1. Page Configuration for an Awestruck Look
st.set_page_config(page_title="TN Agri-Graph Chatbot", layout="wide", page_icon="🌾")

load_dotenv()
client = OpenAI()

# Custom CSS for modern dark UI and glowing effects
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stTextInput > div > div > input { background-color: #262730; color: white; border-radius: 10px; }
    h1 { color: #4CAF50; text-shadow: 0px 0px 10px rgba(76, 175, 80, 0.3); }
    .chat-card { background: #1a1c23; padding: 15px; border-radius: 15px; margin-bottom: 10px; border-left: 5px solid #4CAF50; }
    </style>
""", unsafe_allow_html=True)

# 2. Language Configuration Mapping
LANG_CONFIG = {
    "English": {
        "title": "🌾 Tamil Nadu Agricultural Schemes Knowledge-Graph RAG",
        "subtitle": "Ask questions about TN agricultural schemes and see how the AI queries contextual data relationships live!",
        "chat_header": "💬 Chat Engine",
        "graph_header": "🌐 Live Interactive Relationship Graph Map",
        "input_placeholder": "Ask about schemes, subsidies, or eligibility...",
        "no_graph": "No direct matching graph paths found.",
        "graph_empty": "Knowledge Graph is currently parsing or empty.",
        "system_instruction": "You are an expert TN Agriculture Advisor. Provide direct, structured assistance using the following verified Knowledge Graph paths to ground your answer. Answer the user's prompt in English."
    },
    "தமிழ் (Tamil)": {
        "title": "🌾 தமிழ்நாடு வேளாண்மை திட்டங்கள் அறிவு வரைபடம் (RAG)",
        "subtitle": "தமிழ்நாடு விவசாயத் திட்டங்களைப் பற்றிய கேள்விகளைக் கேட்டு, தரவுத் தொடர்புகளை AI எவ்வாறு நேரலையாகத் தேடுகிறது என்பதைப் பாருங்கள்!",
        "chat_header": "💬 உரையாடல் பொறி (Chat)",
        "graph_header": "🌐 நேரலை ஊடாடும் உறவு வரைபடக் காட்சி (Graph Map)",
        "input_placeholder": "திட்டங்கள், மானியங்கள் அல்லது தகுதிகள் பற்றி கேளுங்கள்...",
        "no_graph": "நேரடி வரைபடப் பாதைகள் எதுவும் கிடைக்கவில்லை.",
        "graph_empty": "அறிவு வரைபடம் தற்போது காலியாக உள்ளது.",
        "system_instruction": "நீங்கள் ஒரு நிபுணத்துவம் வாய்ந்த தமிழ்நாடு வேளாண்மை ஆலோசகர். உங்கள் பதிலை வழங்க, கொடுக்கப்பட்டுள்ள சரிபார்க்கப்பட்ட அறிவு வரைபடப் பாதைகளைப் பயன்படுத்தவும். பயனரின் கேள்விக்கு முழுமையாகத் தமிழில் தெளிவாகப் பதிலளிக்கவும்."
    }
}

# 3. Sidebar Language Selector Bar
with st.sidebar:
    st.markdown("### 🌐 Language Settings / மொழி அமைப்புகள்")
    selected_lang = st.selectbox("Choose Language / மொழியைத் தேர்ந்தெடுக்கவும்:", list(LANG_CONFIG.keys()))

# Get translation strings based on selection
text_bundle = LANG_CONFIG[selected_lang]

st.title(text_bundle["title"])
st.write(text_bundle["subtitle"])

# 4. Load and Build Local Graph Knowledge base
@st.cache_data
def build_graph():
    G = nx.DiGraph()
    try:
        with open("knowledge_graph_data.json", "r", encoding="utf-8") as f:
            kg_list = json.load(f)
        for item in kg_list:
            for node in item.get("nodes", []):
                G.add_node(node["id"], type=node.get("type", "Unknown"), name=node.get("name", node["id"]))
            for rel in item.get("relationships", []):
                G.add_edge(rel["source"], rel["target"], type=rel["type"])
    except Exception:
        pass
    return G

G = build_graph()

# Create Layout Columns
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader(text_bundle["chat_header"])
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Render previous messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User Input handling
    if user_query := st.chat_input(text_bundle["input_placeholder"]):
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        # GRAPH-RAG LOOKUP ENGINE: Substring Matching on Entities
        relevant_context = []
        matched_nodes = [n for n in G.nodes if user_query.lower() in str(n).lower()]
        
        # Pull localized 1-degree relationship subgraphs as our RAG context
        for node in matched_nodes:
            attrs = G.nodes[node]
            relevant_context.append(f"Entity: {attrs.get('name')} ({attrs.get('type')})")
            for neighbor in G.neighbors(node):
                edge_data = G.get_edge_data(node, neighbor)
                relevant_context.append(f"- [{attrs.get('name')}] --({edge_data.get('type')})--> [{G.nodes[neighbor].get('name')}]")

        context_str = "\n".join(relevant_context) if relevant_context else text_bundle["no_graph"]

        # Dynamic System Prompt injecting language logic
        system_prompt = f"""{text_bundle["system_instruction"]}
        
        [Knowledge Graph Context Paths]:
        {context_str}
        """
        
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query}
                ]
            )
            answer = completion.choices[0].message.content
            response_placeholder.markdown(answer)
            
        st.session_state.messages.append({"role": "assistant", "content": answer})

with col2:
    st.subheader(text_bundle["graph_header"])
    
    if G.number_of_nodes() > 0:
        # Build interactive PyVis HTML output canvas
        net = Network(height="550px", width="100%", bgcolor="#1a1c23", font_color="white", directed=True)
        
        for node, attrs in G.nodes(data=True):
            node_type = attrs.get("type", "Unknown")
            # Color-code nodes dynamically based on Entity Type for visual appeal
            color_map = {"Scheme": "#4CAF50", "Benefit": "#FF9800", "Eligibility": "#00BCD4", "Document": "#E91E63", "Department": "#9C27B0"}
            node_color = color_map.get(node_type, "#90A4AE")
            
            net.add_node(node, label=attrs.get("name", node), title=f"Type: {node_type}", color=node_color, size=22)
            
        for source, target in G.edges():
            edge_attrs = G.get_edge_data(source, target)
            net.add_edge(source, target, label=edge_attrs.get("type", ""), color="#546E7A")
            
        # Set dynamic physics rules for smooth floating effect
        net.toggle_physics(True)
        net.save_graph("temp_graph.html")
        
        # Embed interactive network object directly into Streamlit view
        with open("temp_graph.html", 'r', encoding='utf-8') as f:
            html_content = f.read()
        components.html(html_content, height=570, scrolling=False)
    else:
        st.info(text_bundle["graph_empty"])
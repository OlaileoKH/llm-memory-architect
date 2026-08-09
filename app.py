import streamlit as st
import httpx

# Configure the Streamlit page layout and title
st.set_page_config(page_title="LLM Memory Vault Hub", page_icon="🧠", layout="wide")

# --- 1. CORE MEMORY LOGIC & OLLAMA ENGINE ---
def query_ollama_memory_engine(messages_payload: list):
    """Sends the compiled memory list straight to your local Ollama instance."""
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": "llama3.2:3b",
        "messages": messages_payload,
        "stream": False,
        "options": {"temperature": 0.3}
    }
    try:
        response = httpx.post(url, json=payload, timeout=15.0)
        return response.json().get("message", {}).get("content", "")
    except httpx.ConnectError:
        return "❌ Error: Make sure 'ollama serve' is running in your background terminal!"

# --- 2. STATE MANAGEMENT (The Memory Vault) ---
# Streamlit re-runs the entire script on user interaction. 
# We use st.session_state to persist data across runs.
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- 3. UI SIDEBAR: ARCHITECTURE CONFIGURATION ---
st.sidebar.title("🛠️ Memory Architecture Strategy")
st.sidebar.markdown("Configure how your AI manages tokens and conversational context.")

# Strategy selector
memory_mode = st.sidebar.radio(
    "Select Memory Mode:",
    ("Conversation Buffer Memory (Full History)", "Conversation Window Memory (Sliding Window)")
)

# Configuration for window memory
k_limit = 4
if "Sliding Window" in memory_mode:
    k_limit = st.sidebar.slider(
        "Window Limit (K-messages to remember)", 
        min_value=2, 
        max_value=20, 
        value=4, 
        step=2,
        help="The UI will only send the last K messages to the local M5 chip model."
    )

# Utility button to clear context
if st.sidebar.button("🧹 Wipe Active Memory Vault", use_container_width=True):
    st.session_state.chat_history = []
    st.rerun()

# --- 4. MAIN INTERFACE ---
st.title("🧠 Unified Memory Hub Dashboard")
st.write("An interactive sandbox exploring LLM memory retention strategies using local `llama3.2:3b` parameters.")

# Layout splits: Chat UI on left, Live Memory Diagnostics on right
col_chat, col_diagnostics = st.columns([3, 2], gap="large")

with col_chat:
    st.subheader("💬 Active Chat Window")
    
    # Display the current chat logs elegantly
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            
    # Capture user input text box at bottom of page
    if user_message := st.chat_input("Ask your local Llama anything..."):
        
        # Display the text right away for smooth UX
        with st.chat_message("user"):
            st.write(user_message)
            
        # Step A: Save the user's fresh message to our session database
        st.session_state.chat_history.append({"role": "user", "content": user_message})
        
        # --- STAGE 3: CHOOSE THE FILTER GATES ---
        if "Full History" in memory_mode:
            # Strategy 1: BUFFER MEMORY (Pass everything)
            active_payload = st.session_state.chat_history
        else:
            # Strategy 2: WINDOW MEMORY (Slice latest K items)
            active_payload = st.session_state.chat_history[-k_limit:]
            
        # Step B: Pass the active filtered memory payload to local chip
        with st.chat_message("assistant"):
            with st.spinner("Processing memory tokens..."):
                ai_reply = query_ollama_memory_engine(active_payload)
                st.write(ai_reply)
                
        # Step C: Save the AI's reply to master database so it remembers what it said!
        st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})
        st.rerun()

with col_diagnostics:
    st.subheader("🗄️ Real-Time Memory Diagnostics")
    st.info("Watch how different architectures parse context array payloads under the hood.")
    
    # Mathematical summary tiles
    total_logs = len(st.session_state.chat_history)
    active_logs = total_logs if "Full History" in memory_mode else min(total_logs, k_limit)
    
    metrics_col1, metrics_col2 = st.columns(2)
    metrics_col1.metric(label="Total Database Logs", value=total_logs)
    metrics_col2.metric(label="Active Payload Size", value=active_logs)
    
    # Inspect raw JSON architecture layout
    st.markdown("**Current Active Payload Format Passed to Ollama API:**")
    if total_logs > 0:
        if "Full History" in memory_mode:
            st.json(st.session_state.chat_history)
        else:
            st.json(st.session_state.chat_history[-k_limit:])
    else:
        st.caption("Database is currently empty. Send a chat message to track payload structural data.")

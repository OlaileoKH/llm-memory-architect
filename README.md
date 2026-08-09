# 🧠 Unified Memory Hub Dashboard

An interactive Streamlit web dashboard designed to demonstrate structural differences between **Conversation Buffer Memory** and **Conversation Window Memory** configurations during LLM orchestration. 

This repository expands a local terminal chat loop architecture into a production-ready graphical sandbox interface utilizing local model nodes.

## 🚀 System Architecture Layout
- **Front End Dashboard:** Streamlit UI (Split view chat simulator & active JSON engine tracker)
- **Local Inference Engine:** Ollama running `llama3.2:3b` or equivalent configurations
- **Data Persistence:** Memory vault tracking structures via application session states

---

## 💻 Technical Prerequisites
Ensure your local host contains the following software environments:

1. **Python 3.9+** Installed
2. **Ollama** App running engine instances locally ([Download Ollama](https://ollama.com))
3. Model parameters deployed via your workstation command prompt terminal:
   ```bash
   ollama run llama3.2:3b
   ```

---

## ⚙️ Installation & App Launch 

1. **Clone the repository files to your storage drive:**
   ```bash
   git clone https://github.com
   cd YOUR_REPOSITORY_NAME
   ```

2. **Deploy a Python virtual environment wrapper:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install streamlit httpx
   ```

4. **Launch the web application node:**
   ```bash
   streamlit run app.py
   ```
   *Your browser will instantly navigate into `http://localhost:8501` automatically.*

---

## 🛠️ Sandbox Configurations & Features

### 1. Conversation Buffer Memory Mode
- **Logic:** Forwards the absolute complete chat list transcript parameters straight to the model API payload.
- **Risk:** High chance of context ceiling breakdowns or slower inference loops once total token count surpasses parameters.

### 2. Conversation Window Memory Mode (Sliding Window)
- **Logic:** Restricts input context strings by slicing array objects strictly to the latest `K` messages utilizing clean Python slice methods (`[-K:]`).
- **Benefit:** Guarantees absolute protection against out-of-memory token threshold errors.

### 3. Diagnostic Stream Logs
- Real-time performance monitors layout structural JSON representations so developers can evaluate current array parameters payload data instantly.

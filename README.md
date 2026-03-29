# 📈 ET Arth-Sarthi: AI Money Mentor
**ET AI Hackathon 2026 Submission**  
**Track:** Problem Statement 9 (AI Money Mentor)  

## 🎯 Overview
95% of Indians lack access to personalized financial planning. ET Arth-Sarthi is an autonomous, agentic financial advisor designed to live on WhatsApp/Web. It turns savers into confident investors by providing zero-hallucination math calculations and compliance-checked advice.

## 🧠 The "Wow" Factor: Agentic Architecture
Standard LLMs hallucinate financial math. To solve this, ET Arth-Sarthi uses a **LangGraph Agentic Workflow**. The LLM does *not* do the math itself. Instead, it acts as an orchestrator that triggers isolated Python-REPL tools to calculate SIPs and Taxes with 100% accuracy.

### Core Features:
1. **Tax Wizard 2026:** Calculates Old vs. New tax regimes based on the latest 2026 tax slabs.
2. **FIRE SIP Calculator:** Precision compounding calculations for early retirement.
3. **Guardrails:** Built using `langgraph.prebuilt` to ensure the agent only uses approved tools and cannot hallucinate numbers.

---

## ⚙️ Setup & Installation Instructions

**Prerequisites:**
* Python 3.10 or higher installed.
* An OpenAI API Key (`gpt-4-turbo`).

**1. Clone the repository**
```bash
git clone https://github.com/Mrina29/ET_Arth_Sarthi.git
cd ET_Arth_Sarthi

2. Create and activate a virtual environment
Windows: python -m venv venv and then venv\Scripts\activate
Mac/Linux: python3 -m venv venv and then source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Set up Environment Variables
Create a .env file in the root directory and add your OpenAI API key:
OPENAI_API_KEY=sk-your-actual-api-key-here

5. Run the Application

streamlit run app.py
The app will automatically open in your browser at http://localhost:8501.


# 🧠 Customer Onboarding Agent (Local LLM Powered)

A **Customer Onboarding Agent** that transforms raw product documentation into a  
🎯 **personalized, role-aware onboarding plan** — powered by a **local LLM using Ollama**.

This project is designed to be **privacy-first, cost-free, offline**, and **cleanly architected** for real-world use.

---

## 🚀 Project Overview

Modern SaaS products often overwhelm new users with long documentation.

This project solves that by:

- 📄 Ingesting raw product documentation  
- 👤 Understanding the user’s **role, experience, and goal**  
- 🧠 Generating a **clear, step-by-step onboarding roadmap**  
- 📴 Running **entirely offline** using an open-source LLM  

No API keys. No billing. No token limits.

---

## ✨ Key Features

- 🧩 Personalized onboarding plans  
- 📘 Handles long and unstructured documentation  
- 👤 User-aware responses (role, experience, goal)  
- ⚡ Fully offline execution  
- 🔐 Privacy-first (data never leaves your machine)  
- 🖥️ Streamlit-based UI  
- 🧠 Local inference via **Ollama (Mistral)**  

---

## 🏗️ Architecture Overview

```text
User
 ↓
Streamlit UI (app.py)
 ↓
Document Processing (document_loader.py)
 ↓
Prompt Construction (prompts.py)
 ↓
LLM Interface (onboarding_agent.py)
 ↓
Local LLM via Ollama (Mistral)


---

## 📂 Project Structure

CustomerOnboardingAgent/
├── app.py                  # Streamlit UI & app logic
├── onboarding_agent.py     # LLM interface (Ollama)
├── document_loader.py      # Document chunking & context prep
├── prompts.py              # Prompt templates
├── data/
│   └── sample_docs.txt     # Example documentation
├── .env                    # Environment variables (optional)
├── requirements.txt
└── README.md

---

## 🤖 Why Ollama Instead of OpenAI or Gemini?

### ❌ Limitations of Cloud APIs
- Paid APIs (no real free tier)
- Token limits and quotas
- Billing dependency
- Internet required
- Risk of API or model deprecations

### ✅ Why Ollama?

| Benefit | Explanation |
|------|------------|
| 💰 Free | No API costs |
| 🔒 Private | Data never leaves your machine |
| 📴 Offline | Works without internet |
| ⚙️ Flexible | Switch models easily |
| 🧠 Real LLM | Not a mock or toy model |
| 📈 Scalable | Can later swap back to cloud LLMs |

Ollama enables this project to be **practically usable**, not just a demo.

---

## 🧠 Model Used

- **Model:** `mistral`
- **Provider:** Ollama (local inference)
- **Endpoint:** `http://localhost:11434/api/generate`

---

## 🛠️ Setup Instructions

### 1️⃣ Install Ollama
```bash
brew install ollama
ollama pull mistral
pip install -r requirements.txt
streamlit run app.py

## Example Input
FlowOps is a cloud-based workflow automation platform.
Features include:
- Visual workflow builder
- GitHub & Slack integrations
- Automated triggers
- Execution logs

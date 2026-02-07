# 🧠 Customer Onboarding Agent (Local LLM Powered)

A **Customer Onboarding Agent** that converts raw product documentation into a **personalized onboarding plan** based on a user’s role, experience level, and goal — powered by a **local Large Language Model using Ollama**.

This project focuses on **cost-free, offline, and privacy-friendly AI**, avoiding paid API dependencies while keeping the architecture scalable and clean.

---

## 🚀 Project Overview

Modern products come with extensive documentation, which often overwhelms new users. This project solves that problem by:

- Compressing long product documentation
- Understanding user profiles (role, experience, goal)
- Generating a **clear, step-by-step onboarding plan**
- Running **entirely on a local machine** using an open-source LLM

---

## ✨ Key Features

- 🧩 Personalized onboarding plans  
- 📄 Accepts raw product documentation  
- 👤 User-aware responses (role, experience, goal)  
- ⚡ Runs offline (no API calls)  
- 🔐 No API keys, no quotas, no billing risk  
- 🖥️ Simple UI built with Streamlit  
- 🧠 Powered by Mistral LLM via Ollama  

---

## 🏗️ Architecture Overview

User (UI)
↓
Streamlit App (app.py)
↓
Document Processing (document_loader.py)
↓
Prompt Construction (prompts.py)
↓
LLM Interface (onboarding_agent.py)
↓
Ollama Local Model (Mistral)

The LLM is fully abstracted behind a single function, making it easy to switch providers in the future.

---

## 📂 Project Structure

CustomerOnboardingAgent/
│
├── app.py # Streamlit UI and app logic
├── onboarding_agent.py # LLM interaction (Ollama)
├── document_loader.py # Document chunking / context prep
├── prompts.py # Prompt templates
├── data/
│ └── sample_docs.txt # Example documentation
├── .env # Environment variables (optional)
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

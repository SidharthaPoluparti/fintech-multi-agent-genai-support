# 🏦 Fintech Multi-Agent GenAI Customer Support System

An **enterprise-style multi-agent GenAI system** that automates fintech customer support using **role-based AI agents**, **policy enforcement**, **QA validation**, and **deterministic orchestration**.

This project demonstrates how **real companies design safe and reliable GenAI systems** — not just chatbots.

---

## 🚀 What This Project Demonstrates

Most GenAI demos rely on a single prompt.

This system shows how production-grade AI pipelines are structured:

```
Customer Message
      ↓
Ticket Intake Agent (classification)
      ↓
Policy & Context Agent (business rules)
      ↓
Resolution Agent (LLM response)
      ↓
QA / Risk Agent (compliance check)
      ↓
Orchestrator (final decision)
```

LLMs are used **only for reasoning and language**.  
All decisions, safety checks, and policies are **deterministic**.

---

## 🧠 Agents in the System

| Agent | Responsibility |
|------|-----------------|
| Ticket Intake Agent | Converts raw complaint into structured ticket (issue, urgency, sentiment, escalation) |
| Policy & Context Agent | Applies strict fintech rules and allowed actions |
| Resolution Agent | Generates customer response within policy constraints |
| QA / Risk Agent | Audits response for violations and hallucinations |
| Orchestrator | Controls full flow and decides auto-resolve vs escalation |

---

## 🛠 Tech Stack

- Python
- Ollama (Local LLM – Mistral)
- Streamlit (UI)
- Requests
- Multi-agent architecture (no heavy frameworks)

---

## 💡 Why This Is Different from a Chatbot

This system:

- Prevents hallucinations
- Enforces business policies
- Separates reasoning from control
- Mimics real enterprise AI architecture
- Works fully offline using local LLMs

---

## ▶️ Run Locally (Ollama Mode)

### 1️⃣ Install Ollama
https://ollama.com

```bash
ollama pull mistral
```

### 2️⃣ Setup environment

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
streamlit run app.py
```

---

## 🧪 Example Input

```
Money debited but payment failed. I am very angry.
```

The system will:
- Classify the ticket
- Apply fintech policies
- Generate a safe response
- Run compliance audit
- Decide whether to auto-resolve or escalate

---

## 📂 Project Structure

```
fintech_support_ai/
│
├── agents/
│   ├── ticket_intake.py
│   ├── policy_context.py
│   ├── resolution_agent.py
│   └── qa_agent.py
│
├── tests/
├── orchestrator.py
├── app.py
├── requirements.txt
└── README.md
```

---

## 🎯 Key Engineering Concepts Demonstrated

- Multi-agent orchestration
- Policy-driven GenAI design
- Hallucination control
- Deterministic AI pipelines
- Local LLM integration
- Production-style architecture

---

## 🧠 Interview Talking Point

> “I built a multi-agent GenAI system for fintech customer support where LLMs are restricted to reasoning and language, while policy enforcement, validation, and orchestration remain deterministic.”

---

## 📌 Future Improvements

- Retry/Refiner agent for failed QA
- Memory for conversation history
- Logging & metrics
- Docker deployment with Ollama
- Optional cloud deployment mode

---

## 👤 Author

**Sidhartha** – AI/ML Engineer focused on practical GenAI system design.

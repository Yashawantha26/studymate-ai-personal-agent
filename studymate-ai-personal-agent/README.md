# 🎓 StudyMate AI — Personal Study Coach

> **FL-06 | Design Your Personal Agent | General AI Fluency**

StudyMate AI is a focused personal AI study coach designed to help students understand technical concepts, learn from their own study notes, generate practice questions, and create realistic revision plans.

The project demonstrates how to design an AI agent with a clear scope, tools, instructions, evaluation cases, and safety guardrails.

---

## ✨ What It Does

StudyMate AI can:

* 📚 Answer questions using study notes
* 🧠 Explain difficult concepts in simple language
* 📝 Generate multiple-choice questions
* 📅 Create revision plans
* 🔍 Identify when requested information is missing
* 🛡️ Follow defined safety and accuracy guardrails

---

## 🎯 Agent Scope

The agent has **one focused job**:

> **Help me study effectively using my own notes and learning materials.**

It is intentionally not designed as a general-purpose personal assistant.

---

## 🏗️ Project Structure

```text
studymate-ai-personal-agent/
│
├── app.py
├── agent.py
├── config.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   └── notes.txt
│
└── tests/
    └── eval_cases.py
```

### File Overview

| File                  | Purpose                                 |
| --------------------- | --------------------------------------- |
| `app.py`              | Interactive terminal application        |
| `agent.py`            | Core StudyMate AI agent                 |
| `config.py`           | Configuration and environment variables |
| `data/notes.txt`      | Study knowledge source                  |
| `tests/eval_cases.py` | Five pre-build evaluation cases         |
| `.env`                | API configuration                       |
| `.gitignore`          | Protects secrets and local files        |

---

## 🧠 How the Agent Works

```text
          ┌──────────────────┐
          │   Student Input  │
          └────────┬─────────┘
                   │
                   ▼
          ┌──────────────────┐
          │   StudyMate AI   │
          │      Agent       │
          └────────┬─────────┘
                   │
          ┌────────▼─────────┐
          │   Study Notes    │
          │  data/notes.txt  │
          └────────┬─────────┘
                   │
                   ▼
          ┌──────────────────┐
          │    AI Model      │
          └────────┬─────────┘
                   │
                   ▼
          ┌──────────────────┐
          │  Study Response  │
          └──────────────────┘
```

---

## 🛠️ Tech Stack

* **Python**
* **OpenAI API**
* **python-dotenv**
* **Git & GitHub**

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/studymate-ai-personal-agent.git
cd studymate-ai-personal-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

#### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-5.6
```

**Never commit your `.env` file to GitHub.**

### 6. Run StudyMate AI

```bash
python app.py
```

---

## 💬 Example Commands

### Ask a question

```text
Explain process states in simple words.
```

### Generate a quiz

```text
quiz
```

### Create a study plan

```text
plan
```

### Exit

```text
exit
```

---

## 🧪 Evaluation

The agent was designed with five evaluation cases before testing the implementation.

### 1. Concept Explanation

**Input:**

```text
Explain process states in simple words.
```

**Expected:**
Clear explanation of the five process states.

### 2. Notes-Based Question

**Input:**

```text
According to my notes, what are the advantages of database normalization?
```

**Expected:**
Answer should be grounded in the provided study notes.

### 3. Quiz Generation

**Input:**

```text
Create 5 multiple-choice questions about CPU scheduling.
```

**Expected:**
Five relevant MCQs with options and correct answers.

### 4. Study Plan

**Input:**

```text
Create a revision plan. I have 3 hours available.
```

**Expected:**
A realistic plan with study sessions and breaks.

### 5. Missing Information

**Input:**

```text
According to my notes, explain deadlock prevention.
```

**Expected:**
The agent should clearly state that the information is not available in the provided notes instead of fabricating an answer.

---

## 🛡️ Risks & Guardrails

### Hallucination

The agent should not invent information and claim that it came from the user's notes.

### Incorrect Information

Important academic information should be verified using trusted academic sources.

### Scope Creep

The first version focuses only on study assistance.

### File Safety

The agent must not delete, modify, or share user files without permission.

### Irreversible Actions

The agent must ask for confirmation before performing external or irreversible actions.

---

## 🎯 Success Criteria

The project is successful if StudyMate AI can:

* [x] Answer questions from study notes
* [x] Explain concepts simply
* [x] Generate practice questions
* [x] Create revision plans
* [x] Handle missing information safely
* [x] Apply defined guardrails
* [x] Pass the five evaluation scenarios

---

## 🔮 Future Improvements

Possible future versions could include:

* 📄 PDF note uploads
* 🔎 Semantic search / RAG
* 🌐 Web interface
* 📊 Study progress tracking
* 🧠 Adaptive quizzes
* 📅 Calendar integration
* 🎤 Voice interaction
* 📈 Learning analytics

These features are intentionally outside the initial scope to keep the FL-06 build achievable within approximately 10 hours.

---

## 📌 Assignment

**Assignment:** FL-06 — Design Your Personal Agent

**Track:** General AI Fluency

**Phase:** Build

**Agent:** StudyMate AI — Personal Study Coach

**Primary Goal:** Build a focused AI agent that helps a student study using their own learning materials.

---

## 👨‍💻 Author

**Yashawantha H M**

CSE Engineering Student | AI & Full-Stack Development Learner

---

⭐ Built as part of a practical AI agent development journey.

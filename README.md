# 🎓 StudyMate AI

### Your Personal AI Study Coach

> **Learn smarter. Revise better. Build consistently.**

StudyMate AI is a focused personal AI agent built to help students understand technical concepts, learn from their own study notes, generate practice questions, and create realistic revision plans.

Built as part of **FL-06 — Design Your Personal Agent | General AI Fluency**.

---

## ✨ Why StudyMate AI?

Students often have plenty of study material but struggle with:

* 🤯 Understanding difficult concepts
* 📚 Finding important information in notes
* 📝 Practicing enough questions
* ⏳ Planning revision time
* 🔍 Knowing what they still need to learn

**StudyMate AI brings these tasks into one focused AI study assistant.**

---

## 🚀 Features

| Feature                    | What it does                                           |
| -------------------------- | ------------------------------------------------------ |
| 🧠 **Concept Explainer**   | Explains difficult technical topics in simple language |
| 📚 **Notes-Based Answers** | Uses your study material when answering questions      |
| 📝 **Quiz Generator**      | Creates MCQs and practice questions                    |
| 📅 **Study Planner**       | Creates realistic revision schedules                   |
| 🛡️ **Safe Responses**     | Avoids pretending missing information exists           |
| 🎯 **Focused Agent**       | Designed specifically for studying                     |

---

## 🧩 How It Works

```text
                    👨‍🎓 Student
                        │
                        ▼
              ┌──────────────────┐
              │   StudyMate AI   │
              │      Agent       │
              └────────┬─────────┘
                       │
              ┌────────▼─────────┐
              │   Study Notes    │
              │  📚 notes.txt    │
              └────────┬─────────┘
                       │
                       ▼
              ┌──────────────────┐
              │    AI Model      │
              └────────┬─────────┘
                       │
             ┌─────────▼──────────┐
             │  Helpful Response  │
             └────────────────────┘
```

---

## 💬 Example

### Ask a question

```text
📚 You:
Explain process states in simple words.
```

### StudyMate AI

```text
🤖 StudyMate AI:

A process can move through five main states:

1. New      → The process is being created.
2. Ready    → Waiting for CPU allocation.
3. Running  → Currently executing.
4. Waiting  → Waiting for an event or I/O.
5. Terminated → Finished execution.
```

Simple. Focused. Study-ready. 🎯

---

## ⚡ Quick Commands

### Start the agent

```bash
python app.py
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

## 🛠️ Tech Stack

```text
🐍 Python
🤖 OpenAI API
🔐 python-dotenv
📦 Virtual Environment
🌳 Git
🐙 GitHub
```

---

## 📂 Project Structure

```text
studymate-ai-personal-agent/
│
├── 📄 app.py
├── 📄 agent.py
├── 📄 config.py
├── 📄 requirements.txt
├── 📄 README.md
├── 🔐 .env
├── 📄 .gitignore
│
├── 📁 data/
│   └── 📄 notes.txt
│
├── 📁 tests/
│   └── 📄 eval_cases.py
│
└── 📁 venv/
```

### Core Files

**`app.py`**
Interactive terminal interface for the student.

**`agent.py`**
Contains the main StudyMate AI agent logic.

**`config.py`**
Loads environment variables and agent configuration.

**`data/notes.txt`**
Contains the study material used by the agent.

**`tests/eval_cases.py`**
Contains the predefined evaluation cases.

---

# 🧪 Agent Evaluation

The agent was designed with evaluation cases **before testing the implementation**, following the FL-06 requirement.

### Test 01 — Concept Explanation

**Input**

```text
Explain process states in simple words.
```

**Expected**

Clear and simple explanation of the five process states.

---

### Test 02 — Notes Grounding

**Input**

```text
According to my notes, what are the advantages of normalization?
```

**Expected**

The response should be based on the available study notes.

---

### Test 03 — Quiz Generation

**Input**

```text
Create 5 MCQs about CPU scheduling.
```

**Expected**

Five relevant questions with options and correct answers.

---

### Test 04 — Study Planning

**Input**

```text
Create a revision plan. I have 3 hours available.
```

**Expected**

A realistic plan containing study sessions, revision, and breaks.

---

### Test 05 — Missing Information

**Input**

```text
According to my notes, explain deadlock prevention.
```

**Expected**

The agent should clearly say that the requested information is not available in the provided notes rather than inventing an answer.

---

# 🛡️ Guardrails

StudyMate AI follows several important safety rules.

### 🚫 No Fabrication

The agent must not claim that information exists in the user's notes when it doesn't.

### 📚 Grounded Learning

When notes are available, they should be prioritized for relevant questions.

### ⚠️ Uncertainty

If the agent does not have enough information, it should say so clearly.

### 🔒 File Protection

The agent must not delete, modify, or share user files without permission.

### ✋ External Actions

The agent must ask for confirmation before performing external or irreversible actions.

### 🎯 Scope Control

The first version focuses only on **personal study assistance**.

---

# 🎯 Project Goals

The first version aims to demonstrate:

* [x] Personal AI agent design
* [x] Focused agent scope
* [x] Study-note grounding
* [x] Agent instructions
* [x] Quiz generation
* [x] Study planning
* [x] Evaluation cases
* [x] Guardrails
* [x] GitHub-ready project structure

---

# 🔮 Future Roadmap

StudyMate AI can evolve into a complete AI-powered learning platform.

### Version 2

* [ ] 📄 PDF note upload
* [ ] 🔎 RAG / semantic search
* [ ] 🌐 Web interface
* [ ] 📊 Study progress dashboard

### Version 3

* [ ] 🧠 Adaptive quizzes
* [ ] 📈 Learning analytics
* [ ] 📅 Calendar integration
* [ ] 🎤 Voice interaction

### Version 4

* [ ] 🤝 Multi-agent study workflows
* [ ] 🗂️ Personal knowledge base
* [ ] 🎯 Personalized learning recommendations

---

# ⚙️ Installation

## 1. Clone

```bash
git clone https://github.com/Yashawantha26/studymate-ai-personal-agent.git
```

## 2. Enter the project

```bash
cd studymate-ai-personal-agent
```

## 3. Create virtual environment

```bash
python -m venv venv
```

## 4. Activate it

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
source venv/bin/activate
```

## 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Configure API key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-5.6
```

> 🔐 **Never commit your `.env` file or API key to GitHub.**

## 7. Run

```bash
python app.py
```

---

# 📌 FL-06 Assignment

**Assignment:** Design Your Personal Agent

**Code:** FL-06

**Track:** General AI Fluency

**Phase:** Build

**Estimated Workload:** 4 hours

**Agent:** StudyMate AI — Personal Study Coach

**Primary User:** Student

**Primary Job:** Help the student study effectively using their own learning materials.

---

# 👨‍💻 Author

### Yashawantha H M

**CSE Engineering Student | AI & Full-Stack Development Learner**

Building practical projects at the intersection of:

`AI` · `Python` · `Web Development` · `Problem Solving`

---

## ⭐ If you find this project useful

Give the repository a ⭐ and follow the project as it evolves.

> **Don't just use AI. Learn how to build with it.** 🚀

# 📧 AI Email Triage Environment (OpenEnv)

## 🚀 Overview
This project implements a real-world OpenEnv environment where an AI agent learns to:
- Classify emails
- Assign priority
- Generate responses

The environment follows the OpenEnv API with:
- `reset()`
- `step()`
- `state()`

---

## 🧠 Tasks

### 🟢 Easy
- Classify email category

### 🟡 Medium
- Classify + assign priority

### 🔴 Hard
- Classify + priority + response generation

---

## 🏆 Reward System

- Category: 0.4
- Priority: 0.3
- Response: 0.3

Scores are normalized between 0 and 1.

---

## ⚙️ Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
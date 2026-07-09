# 🤖 AI-First CRM – HCP Interaction Logger

> 🚀 AI-powered CRM application for logging Healthcare Professional (HCP) interactions using LangGraph, FastAPI, React, PostgreSQL, and Groq LLM.

---

# 📖 Project Overview

AI-First CRM is an intelligent Customer Relationship Management (CRM) application developed for Pharmaceutical Sales Representatives to efficiently record Healthcare Professional (HCP) interactions.

Instead of manually filling lengthy CRM forms, users can simply describe their meeting in natural language. The AI Assistant understands the conversation, extracts important information, and automatically fills the interaction form.

This project combines the power of **React**, **FastAPI**, **PostgreSQL**, **LangGraph**, **LangChain**, and **Groq LLM** to provide an AI-driven workflow that makes interaction logging faster, smarter, and more efficient.

---

# ✨ Features

## 🤖 AI Assistant
- Understands natural language
- Automatically extracts meeting information
- Generates structured CRM data
- Provides intelligent responses

## 👨‍⚕️ HCP Interaction Management
- Search Healthcare Professionals
- Log interactions
- Track attendees
- Record discussion topics
- Capture meeting outcomes
- Store follow-up actions

## 😊 Sentiment Analysis
- Positive
- Neutral
- Negative

## 📄 Materials Management
- Track brochures shared
- Clinical study documents
- Samples distributed

## 📅 Meeting Information
- Date & Time
- Interaction Type
- Attendees
- Voice Note Summary

## ⚡ AI Workflow
- LangGraph Agent
- LangChain Integration
- Groq LLM
- Tool-based reasoning

---

# 🛠 Tech Stack

## 🎨 Frontend
- React.js
- Vite
- JavaScript
- HTML5
- CSS3

## ⚙ Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic

## 🗄 Database
- PostgreSQL

## 🧠 Artificial Intelligence
- LangGraph
- LangChain
- Groq API
- Large Language Model (LLM)

---

# 📂 Project Structure

```
HCP-CRM-AI-MODULE
│
├── backend
│   ├── app
│   ├── venv
│   ├── requirements.txt
│   ├── .env
│   └── seed_data.py
│
├── frontend
│   ├── src
│   ├── public
│   ├── package.json
│   └── vite.config.js
│
├── docker-compose.yml
├── README.md
└── images
```

---

# 🚀 Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Akshatabagewadi/HCP-CRM-AI-MODULE.git
```

---

## 2️⃣ Navigate to Project

```bash
cd HCP-CRM-AI-MODULE
```

---

## 3️⃣ Backend Setup

```bash
cd backend
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Start Backend Server

```bash
uvicorn app.main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

## 4️⃣ Frontend Setup

Open another terminal

```bash
cd frontend
```

Install Packages

```bash
npm install
```

Run Frontend

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# 🤖 LangGraph Workflow

The AI Assistant uses LangGraph to process user interactions through an intelligent workflow.

### 🔹 Input
Natural language interaction from user

⬇

### 🔹 AI Processing
LangGraph Agent analyzes the interaction

⬇

### 🔹 Information Extraction
- Doctor Name
- Interaction Type
- Topics Discussed
- Sentiment
- Materials Shared
- Outcomes
- Follow-up Actions

⬇

### 🔹 CRM Response
Structured interaction data is generated and displayed.

---

# 📸 Screenshots

## 🏠 Home Page
<img width="1307" height="711" alt="AdobeExpressPhotos_0ed681f388274363a1993a856bc6adc4_CopyEdited" src="https://github.com/user-attachments/assets/f56f481b-4e23-4da3-878e-a482c1f15db2" />


## 🤖 AI Assistant
<img width="1360" height="1126" alt="AdobeExpressPhotos_152a03915cc04c86bc81a601c3deb234_CopyEdited - Copy" src="https://github.com/user-attachments/assets/fcc527d1-0c87-405d-b74a-beea0857b2f5" />




# 🎯 Future Improvements

- 🔐 User Authentication
- 📊 Analytics Dashboard
- 📱 Mobile Responsive Design
- 📈 Reports & Charts
- 📧 Email Notifications
- 🎤 Voice-to-Text Logging
- ☁ Cloud Deployment

---

# 👩‍💻 Developer

**Akshata Bagewadi**

🎓 Bachelor of Engineering (Electronics & Communication Engineering)

💻 Passionate about AI, Machine Learning, Data Analytics, and Full Stack Development.

📧 GitHub:
https://github.com/Akshatabagewadi

---

# 📄 License

This project is developed for educational and learning purposes.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

Thank you for visiting this repository! 🚀

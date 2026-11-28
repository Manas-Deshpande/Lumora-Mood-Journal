# 🌿 Lumora – Mood Journal

**A simple and personal space to track your moods, express your thoughts, and reflect on your emotional well-being.**

Lumora is a mood journaling web application that allows users to record their daily moods and maintain a personal journal. It aims to make emotional self-reflection simple and accessible through a clean and user-friendly interface.

## ✨ Features

- **Mood Tracking:** Record your daily mood.
- **Personal Journaling:** Write and save daily thoughts and reflections.
- **Mood History:** View previously recorded mood entries.
- **Entry Management:** View and delete journal entries.
- **REST API:** Backend APIs built using FastAPI.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| HTML | Application structure |
| Tailwind CSS | Styling and responsive UI |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| FastAPI | REST API development |

## 📁 Project Structure

```text
lumora_mood_journal/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Lumora-Mood-Journal.git
```

### 2. Navigate to the project

```bash
cd Lumora-Mood-Journal
```

### 3. Set up the Python virtual environment

```bash
cd backend
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the FastAPI backend

```bash
uvicorn main:app --reload
```

Backend URL: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 6. Run the frontend

Open another terminal:

```bash
cd frontend
python -m http.server 5500
```

Open the application:

http://127.0.0.1:5500

## 🚀 Future Improvements

- Persistent database integration.
- User authentication and personal accounts.
- Mood analytics and visual reports.
- AI-assisted journaling insights.
- Improved mobile responsiveness.

## 🎯 Project Objective

The objective of Lumora is to encourage consistent journaling and emotional self-awareness through a simple digital platform.

**Note:** Lumora is a personal journaling tool and is not intended to diagnose or treat mental health conditions.

## 👨‍💻 Developer

Developed as a personal software development project to explore frontend development, Python backend development, and REST API integration.

---

⭐ If you find this project interesting, consider giving the repository a star!

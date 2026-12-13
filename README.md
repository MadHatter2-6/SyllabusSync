# 🎓 SyllabusSync AI: Automated Semester Time Manager

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-DataFrames-150458?logo=pandas&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-AI%20Powered-8E75B2?logo=googlegemini&logoColor=white)

## 📌 Overview
**SyllabusSync AI** is a Python-based web application designed to solve one of the biggest challenges for college students taking multiple technical courses: **centralized time management and deadline tracking**. 

Instead of manually copying dozens of assignment due dates from course syllabi (Plans of Instruction) into calendars and to-do lists, SyllabusSync AI parses course schedules into an interactive dashboard and exports them simultaneously to **Google Calendar / Outlook (`.ics`)** and **VS Code Markdown Journals (`.md`)**.

---https://github.com/MadHatter2-6

## ✨ Key Features
* **📂 Syllabus File Uploader:** Supports course Plan of Instruction documents (`.pdf` and `.txt`).
* **📊 Interactive Data Grid:** Built with `pandas` and Streamlit's `st.data_editor`, allowing users to dynamically edit, add, or remove assignments, due dates, and categories in real time before syncing.
* **📅 Universal Calendar Export (`.ics`):** Automatically converts assignment tables into standardized iCalendar files ready for one-click import into **Google Calendar**, **Microsoft Outlook**, or **Apple Calendar**.
* **📝 VS Code Markdown Generator:** Instantly formats course schedules into clean Markdown task lists (`- [ ]`) for developer-style study journals in VS Code.
* **🔔 Customizable Reminders:** Configurable lead-time settings for upcoming labs, quizzes, and exams.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Frontend / UI Framework:** [Streamlit](https://streamlit.io/)
* **Data Manipulation:** [Pandas](https://pandas.pydata.org/)
* **Calendar Serialization:** [`ics` (iCalendar Library)](https://pypi.org/project/ics/)
* **Document Parsing & AI Integration (Roadmap):** `pypdf` & `google-genai` (Gemini API)

---

## 🚀 Getting Started (Run Locally)

### 1. Clone the repository
```bash
git clone https://github.com/MadHatter2-6/SyllabusSync-AI.git
cd SyllabusSync-AI
### 2. Install Dependencies.
pip install streamlit pandas ics pypdf google-genai
### 3. Launch the Web Dashboard
streamlit run app.py
 Project Roadmap

Phase 1: Build interactive Streamlit UI, editable Pandas DataFrame, .ics Calendar exporter, and VS Code Markdown generator.

Phase 2: Integrate pypdf and the Google Gemini API to automatically extract assignment names and due dates from uploaded PDF syllabi.

Phase 3: Configure automated daily morning agenda notifications (7:00 AM daily briefing even on zero-due-date days).
👤 Author
Blake McHone
Cybersecurity & Programming Student at Greenville Technical College

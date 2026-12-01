# Google ADK – Personal AI Assistant

A beginner-friendly AI assistant built using **Google Agent Development Kit (ADK)** and **Gemini**.

## About the Project

This project is a personal AI assistant designed to answer questions, explain technical concepts, and help users with programming and learning.

It uses Google's Agent Development Kit to create and run an AI agent powered by the Gemini model.

## Features

- Answers general user questions.
- Explains technical topics in simple English.
- Helps with Python and programming.
- Provides examples when needed.
- Breaks complex topics into smaller steps.

## Technologies Used

- Python
- Google Agent Development Kit (ADK) 2.15.1
- Google Gemini API
- VS Code

## Project Structure

```text
Google-ADK-Project/
│
├── my_agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── .env
│   └── .gitignore
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Google-ADK-Project
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file inside the `my_agent` folder.

Add your Gemini API key:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Never share or upload your actual API key.

## Run the Agent

### Terminal interface

```bash
python -m google.adk.cli run my_agent
```

### Web interface

```bash
python -m google.adk.cli web --port 8000
```

Open your browser:

`http://localhost:8000`

## Future Improvements

- Add Google Search capabilities.
- Integrate custom Python tools.
- Implement conversation memory.
- Build a multi-agent system.
- Add voice interaction.

## Author

**Hanuman Saladi**

GitHub: [@hanumansaladi](https://github.com/hanumansaladi)

---

*This project is being developed as a learning journey into AI agents and Google's Agent Development Kit.*
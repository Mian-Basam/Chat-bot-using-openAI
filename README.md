<div align="center">

# Flask GPT Chatbot

### Context-aware OpenAI chatbot with saved conversation history

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?style=for-the-badge&logo=openai&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-History-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-16A34A?style=for-the-badge)

[**Features**](#features) &nbsp;•&nbsp; [**Quick Start**](#getting-started) &nbsp;•&nbsp; [**Tech Stack**](#tech-stack) &nbsp;•&nbsp; [**Structure**](#project-structure)

</div>

---

## Overview

A Flask web app that wraps the OpenAI API in a simple chat interface. Each question is sent along with the previous turns, so answers stay in context, and every exchange is saved to SQLite so you can browse the history.

## Features

- Context-aware replies: prior messages are sent with each request
- Conversation history page backed by SQLite (Flask-SQLAlchemy)
- Separate history for each browser, linked by a signed session cookie
- Automated tests that run on every push, with no API key needed
- Jinja2 templates with a lightweight CSS theme
- API key loaded from environment variables, never hard-coded
- Dockerfile for a reproducible Python 3.12 environment

## Project structure

```
ChatbotUsingFlask/
├── app.py                 # Entry point
├── .env.example           # Copy to .env and add your key
└── website/
    ├── __init__.py        # App factory, DB setup (database.db is created on first run)
    ├── routes.py          # Routes and OpenAI call
    ├── models.py          # Message model for chat history
    ├── static/mainpage.css
    └── templates/         # base, history, response_view
Dockerfile
requirements.txt
```

## Getting started

```bash
git clone https://github.com/Mian-Basam/Chat-bot-using-openAI.git
cd Chat-bot-using-openAI
pip install -r requirements.txt

cd ChatbotUsingFlask
cp .env.example .env        # then set OPENAI_API_KEY and SECRET_KEY
flask run --host=0.0.0.0
```

Open http://127.0.0.1:5000.

### Tests

```bash
pip install pytest
python -m pytest            # from ChatbotUsingFlask/
```

### With Docker

```bash
docker build -t flask-chatbot .
docker run -p 5000:5000 --env-file ChatbotUsingFlask/.env flask-chatbot
```

## Tech stack

Python · Flask · Flask-SQLAlchemy · SQLite · OpenAI Python SDK · Jinja2 · Docker

---

<div align="center">

**Built by [Mian Basam Ahmad](https://github.com/Mian-Basam)** · Software Engineer & Tech Lead

[![Blog](https://img.shields.io/badge/Blog-mian--basam.github.io-222222?style=flat-square&logo=githubpages&logoColor=white)](https://mian-basam.github.io) [![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mian-basam-ahmad-68b997147/) [![GitHub](https://img.shields.io/badge/GitHub-Mian--Basam-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Mian-Basam)

<sub>Released under the <a href="LICENSE">MIT License</a>.</sub>

<sub>If this project helped you, consider giving it a ⭐</sub>

</div>

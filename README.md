# Basic LLM Chatbot

[![Streamlit App](https://img.shields.io/badge/Streamlit-Live%20Demo-FF4B4B?logo=streamlit&logoColor=white)](https://basic-llm-chatbot.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.15+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Groq](https://img.shields.io/badge/Powered%20by-Groq-F55036)](https://groq.com/)

A lightweight AI chat app built with **Streamlit** and **Groq**. It streams responses in real time, keeps conversation context during a session, and lets you start a fresh chat at any moment.

<div align="center">

[**Open the live app**](https://basic-llm-chatbot.streamlit.app/)

</div>

## Features

- Real-time streaming replies
- Conversation memory within the current session
- Simple sidebar control to start a new chat
- Friendly API-key setup error handling
- OpenAI GPT OSS 20B model served through Groq

## Quick start

### 1. Get a Groq API key

Create an API key from the [Groq Console](https://console.groq.com/home).

### 2. Clone and install

```bash
git clone https://github.com/shikharrr/First_LLM_Call.git
cd First_LLM_Call
```

With [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Or with pip:

```bash
python -m pip install -r requirements.txt
```

### 3. Add your API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

### 4. Run the app

```bash
streamlit run FIrst_LLM_Call.py
```

Then open the local URL shown in your terminal, usually `http://localhost:8501`.

## Project structure

```text
First_LLM_Call/
├── FIrst_LLM_Call.py  # Streamlit chat interface
├── pyproject.toml     # Project and uv dependencies
├── requirements.txt   # Exported Python dependencies
└── README.md
```

## Tech stack

- [Streamlit](https://streamlit.io/) - interactive web interface
- [Groq](https://groq.com/) - fast LLM API
- [python-dotenv](https://pypi.org/project/python-dotenv/) - environment variable loading

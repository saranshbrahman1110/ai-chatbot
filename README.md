🤖 AI Chatbot Using LLMs

A full-stack AI chatbot application built using FastAPI for the backend, Streamlit for the frontend, and Large Language Models (LLMs).
This project demonstrates how to build a production-style AI system with clean architecture and API-driven design.

📌 Objective

Design and implement a full-stack AI chatbot application using:

LLM API

FastAPI (Backend)

Streamlit (Frontend)

Python

GitHub for version control

✨ Features

Interactive chat UI

REST API backend

Swagger documentation

LLM-powered responses

Environment variable configuration

Modular architecture

Easy to extend

📁 Project Structure
ai-chatbot/
│
├── backend/
│   ├── main.py
│   ├── llm.py
│   ├── schemas.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .env.example
└── README.md

⚙️ Setup Instructions
1. Clone the Repository
git clone <your-repository-url>
cd ai-chatbot

2. Create Virtual Environment

Mac/Linux:

python3 -m venv venv
source venv/bin/activate


Windows:

python -m venv venv
venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Environment Variables

Create a .env file in the root directory:

GROQ_API_KEY=your_api_key_here
OPENAI_API_KEY=your_api_key_here

5. Run Backend Server
uvicorn backend.main:app --reload


Open API Docs:

http://127.0.0.1:8000/docs

6. Run Frontend

Open a new terminal:

streamlit run frontend/app.py

🧪 API Test Example
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Explain FastAPI in one line"}'

🛠️ Tech Stack

Python

FastAPI

Streamlit

LLM APIs

GitHub

🚧 Known Limitations

Requires valid LLM API key

No authentication yet

No database persistence

📌 Future Improvements

User login system

Chat history storage

Docker support

Deployment guide

Streaming responses

UI improvements

📄 License

This project is for educational purposes only.

👨‍💻 Author

Saransh Sharma
AI Domain Project – Build an AI Chatbot Using LLMs


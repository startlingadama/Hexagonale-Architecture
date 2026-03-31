# AI-Powered Financial System

A production-ready financial system utilizing **Hexagonal Architecture (Ports & Adapters)**, **Domain-Driven Design (DDD)**, and **Google Gemini** for AI-driven financial insights.

## 🧱 Architecture Overview

This project is built using strictly **Hexagonal Architecture**. 
* **Domain Layer (`app/domain/`)**: Pure Python. Contains our financial Entities (`Account`, `Transaction`) and pure business rules. No external dependencies.
* **Application Layer (`app/application/`)**: Contains Use Cases (e.g., `AnalyzeAccountUseCase`) that orchestrate domain logic and define `Ports` (interfaces) for external services.
* **Infrastructure Layer (`app/infrastructure/`)**: Contains `Adapters` (Concrete implementations) for the ports. Here we implemented `GeminiAIAdapter` (LangChain + Gemini) and `SQLiteTransactionRepository`.
* **Interfaces Layer (`app/interfaces/`)**: The primary adapters (driving adapters) such as FastAPI routes/controllers.

## 🛠 Tech Stack

* **Backend Framework**: FastAPI (Python 3.10+)
* **AI Integration**: Google Gemini via LangChain
* **Database**: SQLite (built-in)
* **Architecture**: Hexagonal Architecture + DDD

## 📁 Folder Structure

```
.
├── app
│   ├── application
│   │   ├── ports
│   │   └── use_cases
│   ├── domain
│   │   ├── entities
│   │   ├── services
│   │   └── value_objects
│   ├── infrastructure
│   │   ├── adapters
│   │   │   ├── ai
│   │   │   └── database
│   │   └── config
│   └── interfaces
│       └── api
├── .env.example
├── main.py
├── prompt.md
└── requirements.txt
```

## 🚀 Installation & Setup

1. **Clone the repository and enter the directory.**
2. **Setup Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables:**
   Copy `.env.example` to `.env` and add your Google Gemini API Key.
   ```bash
   cp .env.example .env
   ```

## 🎯 Usage (API Examples)

Start the FastApi server and the Celery worker (requires Redis):

Using Docker Compose (Recommended for Async Processing):

```bash
docker-compose up --build
```

Or manually:

1. Start Redis: `docker run -p 6379:6379 -d redis`
2. Start API: `uvicorn main:app --reload`
3. Start Worker: `celery -A app.infrastructure.config.celery_app worker --loglevel=info`

**1. Synchronous Analysis**
**POST `/api/v1/analyze`**
Analyzes a subset of transactions and retrieves AI-generated financial insights directly.

**2. Asynchronous Analysis (Celery)**
**POST `/api/v1/analyze-async`**

```json
{
  "account_name": "Checking Account",
  "initial_balance": 1500.0,
  "transactions": []
}
```

*Returns a `task_id`.*

**GET `/api/v1/analyze-status/{task_id}`**
*Check the status or get the result once completed.*

## 🔮 Future Improvements

* **Database Switch**: Swap `SQLiteTransactionRepository` with a `PostgresTransactionRepository` seamlessly (the beauty of Ports & Adapters!).
* **Multi-LLM Strategy**: Add an `OpenAIAdapter` implementing `AIAssistantPort` and switch between models via `config`.

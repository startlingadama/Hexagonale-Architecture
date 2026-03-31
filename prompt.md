You are a **Senior Software Architect specialized in Hexagonal Architecture (Ports & Adapters)**, Domain-Driven Design (DDD), and AI systems integration.

Your task is to design and scaffold a **production-ready Python project** with the following constraints:

---

# 🎯 PROJECT CONTEXT

We are building an **AI-powered financial system** with:

* Core domain: **Financial / Accounting (Comptabilité)**
* External AI: **Google Gemini via LangChain**
* Backend API: **FastAPI**
* Database: **SQLite**
* Async processing: optional (Celery + Redis ready design)
* Clean architecture: **Hexagonal Architecture (Ports & Adapters)**

---

# 🧱 ARCHITECTURE REQUIREMENTS

Follow strictly **Hexagonal Architecture principles**:

## 1. DOMAIN (CORE - BUSINESS LOGIC)

* Pure Python (NO external dependencies)
* Contains:

  * Entities (e.g. Transaction, Account, Portfolio)
  * Value Objects
  * Domain Services
  * Business rules (validation, calculations)

## 2. APPLICATION LAYER (USE CASES)

* Orchestrates domain logic
* Defines:

  * Use cases (e.g. AnalyzePortfolio, GenerateFinancialInsights)
  * Interfaces (Ports)

## 3. PORTS (INTERFACES)

Define abstract interfaces for:

* AI service (Gemini)
* Repository (SQLite)
* External services if needed

## 4. ADAPTERS (INFRASTRUCTURE)

Concrete implementations:

* LangChain Gemini adapter
* SQLite repository
* FastAPI controllers (REST API)
* Optional: Celery workers

## 5. ENTRYPOINT

* FastAPI app
* Dependency Injection wiring

---

# 📁 PROJECT STRUCTURE (STRICT)

Generate a clean structure like:

app/
│
├── domain/
│   ├── entities/
│   ├── value_objects/
│   ├── services/
│
├── application/
│   ├── use_cases/
│   ├── ports/
│
├── infrastructure/
│   ├── adapters/
│   │   ├── ai/
│   │   ├── database/
│   │   ├── api/
│   │
│   ├── config/
│
├── interfaces/
│   ├── api/ (FastAPI routes)
│
├── main.py

---

# ⚙️ FEATURES TO IMPLEMENT

Implement at least:

1. Financial entity:

   * Transaction (amount, date, type)
   * Account (balance)

2. Use case:

   * Analyze financial data
   * Generate insights using Gemini

3. AI integration:

   * LangChain + Gemini
   * Prompt template for financial analysis

4. API:

   * POST /analyze
   * Accept JSON financial data
   * Return AI-generated insights

5. Database:

   * SQLite repository for transactions

---

# 🔌 DESIGN CONSTRAINTS

* Use Dependency Injection
* No business logic in FastAPI
* No framework dependency in domain
* Follow SOLID principles
* Async-ready design

---

# 📘 README GENERATION

Also generate a **professional GitHub README.md** including:

## Sections:

* Project Overview
* Architecture (with explanation of Hexagonal Architecture)
* Tech Stack
* Folder Structure
* Installation
* Usage (API examples)
* Future Improvements (Celery, scaling, etc.)

---

# 💡 BONUS (IMPORTANT)

* Add diagrams (ASCII or markdown)
* Add docstrings
* Add typing (Python type hints)
* Add example .env config
* Show how to plug another LLM easily

---

# 🚀 OUTPUT FORMAT

* Full project structure
* Key code files (not everything, but critical parts)
* Clean and readable
* Production mindset (not tutorial-level)

---

Act like a **principal engineer designing a scalable AI system**.

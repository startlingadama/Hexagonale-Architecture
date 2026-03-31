from app.infrastructure.config.celery_app import celery_app
from app.infrastructure.adapters.database.sqlite_repo import SQLiteTransactionRepository
from app.infrastructure.adapters.ai.gemini_adapter import GeminiAIAdapter
from app.application.use_cases.financial_analysis import AnalyzeAccountUseCase
from app.domain.entities.financial import Account, Transaction
import asyncio
from datetime import datetime
import os

@celery_app.task(name="analyze_financial_portfolio")
def analyze_financial_portfolio_task(account_name: str, initial_balance: float, transactions_data: list):
    # This task is a Driving Adapter connecting background jobs to Use Cases
    
    # Init dependencies
    repo = SQLiteTransactionRepository()
    ai_key = os.getenv("GOOGLE_API_KEY")
    ai_adapter = GeminiAIAdapter(api_key=ai_key)
    use_case = AnalyzeAccountUseCase(repo, ai_adapter)

    # Reconstruct entities from data (Since Celery accepts JSON only)
    account = Account(name=account_name, balance=initial_balance, transactions=[])
    
    new_transactions = []
    for tx in transactions_data:
        domain_tx = Transaction(
            amount=tx["amount"], 
            type=tx["type"], 
            description=tx["description"], 
            date=datetime.now()
        )
        new_transactions.append(domain_tx)

    # Note: Use case is async, but Celery task is sync.
    # We create a new event loop to execute it since Celery doesn't run async natively
    loop = asyncio.get_event_loop()
    insights = loop.run_until_complete(use_case.execute(account, new_transactions))
    
    return {
        "status": "COMPLETED",
        "account": account_name,
        "final_balance": account.balance,
        "insights": insights
    }

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime
from app.domain.entities.financial import Account, Transaction
from app.application.use_cases.financial_analysis import AnalyzeAccountUseCase
from app.infrastructure.adapters.database.sqlite_repo import SQLiteTransactionRepository
from app.infrastructure.adapters.ai.gemini_adapter import GeminiAIAdapter
from app.infrastructure.adapters.background.tasks import analyze_financial_portfolio_task
from celery.result import AsyncResult
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

# Dependency Injection setup
def get_use_case():
    repo = SQLiteTransactionRepository()
    ai_key = os.getenv("GOOGLE_API_KEY")
    if not ai_key:
        raise HTTPException(status_code=500, detail="Google API Key missing configuration")
    ai_adapter = GeminiAIAdapter(api_key=ai_key)
    return AnalyzeAccountUseCase(repo, ai_adapter)

class TransactionRequest(BaseModel):
    amount: float
    type: str
    description: str

class AnalyzeRequest(BaseModel):
    account_name: str
    initial_balance: float
    transactions: List[TransactionRequest]

@router.post("/analyze")
async def analyze_portfolio(request: AnalyzeRequest, use_case: AnalyzeAccountUseCase = Depends(get_use_case)):
    # Convert DTOs to Domain Entities
    account = Account(name=request.account_name, balance=request.initial_balance, transactions=[])
    
    new_transactions = []
    for tx in request.transactions:
        try:
            domain_tx = Transaction(
                amount=tx.amount, 
                type=tx.type, 
                description=tx.description, 
                date=datetime.now()
            )
            new_transactions.append(domain_tx)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
            
    # Execute Use Case
    try:
        insights = await use_case.execute(account, new_transactions)
        return {
            "account": request.account_name,
            "final_balance": account.balance,
            "insights": insights
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.post("/analyze-async")
async def analyze_portfolio_async(request: AnalyzeRequest):
    # Triggers a Celery task to perform the analysis asynchronously.
    
    # We serialize the request data for Celery
    transactions_data = [
        {"amount": tx.amount, "type": tx.type, "description": tx.description} 
        for tx in request.transactions
    ]
    
    task = analyze_financial_portfolio_task.delay(
        request.account_name,
        request.initial_balance,
        transactions_data
    )
    
    return {"task_id": task.id, "status": "Task submitted asynchronously"}

@router.get("/analyze-status/{task_id}")
async def get_analyze_status(task_id: str):
    task_result = AsyncResult(task_id)
    if not task_result.ready():
        return {"task_id": task_id, "status": task_result.status}
    
    if task_result.failed():
        return {"task_id": task_id, "status": "FAILED", "error": str(task_result.result)}

    return {"task_id": task_id, "status": task_result.status, "result": task_result.result}


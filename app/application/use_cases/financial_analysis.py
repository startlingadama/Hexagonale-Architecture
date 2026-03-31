from typing import List
from app.domain.entities.financial import Transaction, Account
from app.application.ports.interfaces import TransactionRepositoryPort, AIAssistantPort

class AnalyzeAccountUseCase:
    def __init__(self, transaction_repo: TransactionRepositoryPort, ai_assistant: AIAssistantPort):
        self.transaction_repo = transaction_repo
        self.ai_assistant = ai_assistant

    async def execute(self, account: Account, new_transactions: List[Transaction]) -> str:
        # Business logic: orchestrate saving transactions and analyzing them
        for tx in new_transactions:
            account.add_transaction(tx)
            await self.transaction_repo.save(tx)

        # Generate insights
        insights = await self.ai_assistant.generate_financial_insights(account)
        return insights

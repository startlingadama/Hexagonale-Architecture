from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from app.application.ports.interfaces import AIAssistantPort
from app.domain.entities.financial import Account
import os

class GeminiAIAdapter(AIAssistantPort):
    def __init__(self, api_key: str):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.1-flash",
            google_api_key=api_key
        )
        self.prompt_template = PromptTemplate(
            input_variables=["account_name", "balance", "transactions"],
            template="""You are an expert financial advisor. Analyze the following account details:
Account Name: {account_name}
Current Balance: {balance}
Recent Transactions:
{transactions}

Provide actionable financial insights, spending habits, and recommendations."""
        )

    async def generate_financial_insights(self, account: Account) -> str:
        transactions_str = "\n".join([f"- {tx.date}: {tx.type} {tx.amount} ({tx.description})" for tx in account.transactions])
        prompt = self.prompt_template.format(
            account_name=account.name,
            balance=account.balance,
            transactions=transactions_str
        )
        response = self.llm.invoke(prompt)
        return response.content

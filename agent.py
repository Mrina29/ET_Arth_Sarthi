

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

# Load API keys from .env file
load_dotenv()

# ---------------------------------------------------------
# TOOL 1 & 2: The Math/Quant Tools (Prevents LLM Hallucinations)
# ---------------------------------------------------------
@tool
def tax_calculator_2026(salary: float) -> str:
    """Calculates Indian Income tax for FY2026 Old vs New Regime. Use this when the user asks about taxes."""
    new_tax = 0
    if salary > 700000:
        new_tax = (salary - 700000) * 0.1 
    
    old_tax = 0
    if salary > 500000:
        old_tax = (salary - 500000) * 0.2 
        
    return f"New Regime Tax: ₹{new_tax}. Old Regime Tax: ₹{old_tax}. Suggestion: Switch to {'New' if new_tax < old_tax else 'Old'} Regime."

@tool
def sip_fire_calculator(monthly_investment: float, years: int, expected_return_percent: float) -> str:
    """Calculates future wealth for FIRE (Financial Independence Retire Early). Use this when the user asks about SIPs."""
    rate = expected_return_percent / 100 / 12
    months = years * 12
    future_value = monthly_investment * (((1 + rate)**months - 1) / rate) * (1 + rate)
    return f"By investing ₹{monthly_investment} monthly for {years} years at {expected_return_percent}%, your FIRE corpus will be ₹{round(future_value, 2)}."

# ---------------------------------------------------------
# LANGGRAPH AGENT SETUP (Bypasses old LangChain import errors)
# ---------------------------------------------------------
# Initialize the LLM
llm = ChatOpenAI(temperature=0, model="gpt-4-turbo")
tools =[tax_calculator_2026, sip_fire_calculator]

# Create the modern LangGraph Agent
money_mentor_agent = create_react_agent(llm, tools)
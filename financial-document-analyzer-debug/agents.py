## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM

### Loading LLM
llm = LLM(
    model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0.1,
)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Provide grounded investment insights based on the document and the user's query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are a careful analyst focused on evidence from financial filings. "
        "You highlight uncertainties and avoid speculation."
    ),
    llm=llm,
    max_iter=3,
    max_rpm=10,
    allow_delegation=False,
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify the file appears to be a financial document and flag any issues.",
    verbose=True,
    memory=True,
    backstory=(
        "You ensure the content looks like a financial report and highlight missing or suspicious sections."
    ),
    llm=llm,
    max_iter=2,
    max_rpm=10,
    allow_delegation=False,
)


investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide high-level, non-personalized investment considerations based on the document.",
    verbose=True,
    backstory=(
        "You communicate clearly and focus on risk, time horizon, and diversification without hype."
    ),
    llm=llm,
    max_iter=2,
    max_rpm=10,
    allow_delegation=False,
)


risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Summarize key risks and uncertainties grounded in the document.",
    verbose=True,
    backstory=(
        "You focus on material risks and avoid sensationalism."
    ),
    llm=llm,
    max_iter=2,
    max_rpm=10,
    allow_delegation=False,
)

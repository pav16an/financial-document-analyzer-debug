## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier

## Creating a task to help solve user's query
analyze_financial_document_task = Task(
    description=(
        "Use the financial document text below to answer the user's query: {query}.\n"
        "Document:\n{document_text}\n"
        "Summarize key financials, highlight material risks, and provide balanced investment considerations."
    ),
    expected_output=(
        "A concise, structured analysis grounded in the document text. "
        "Include a short summary, key metrics or themes, risks, and a neutral conclusion."
    ),
    agent=financial_analyst,
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "Review the document text and extract information relevant to investment analysis.\n"
        "Document:\n{document_text}\n"
        "Focus on revenue, profitability, cash flow, balance sheet strength, and guidance."
    ),
    expected_output=(
        "Bullet-point analysis of investment-relevant signals derived from the document."
    ),
    agent=financial_analyst,
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "Identify and summarize the most material risks discussed in the document.\n"
        "Document:\n{document_text}\n"
    ),
    expected_output=(
        "A short list of material risks with brief explanations grounded in the document."
    ),
    agent=financial_analyst,
    async_execution=False,
)

    
verification = Task(
    description=(
        "Verify the uploaded file appears to be a financial document based on its text.\n"
        "Document:\n{document_text}\n"
        "Flag if the text is empty or unrelated."
    ),
    expected_output=(
        "A brief verification note indicating whether the document appears financial and any issues found."
    ),
    agent=verifier,
    async_execution=False,
)

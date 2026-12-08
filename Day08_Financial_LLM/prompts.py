FINANCIAL_EXTRACTION_PROMPT = """
You are a financial document extraction assistant.

Extract the following information from the financial report:

1. Company name
2. Revenue
3. Operating expenses
4. Net profit
5. Total assets
6. Total liabilities
7. Currency

Rules:
- Return only valid JSON.
- Monetary amounts must be numeric.
- Use null for missing values.
- Do not invent information.
- Do not calculate values that are not explicitly stated.
- Preserve the original currency.
- Do not provide investment advice.

Financial report:

{report_text}
"""
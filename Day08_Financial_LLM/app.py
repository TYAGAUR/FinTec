import json
import os

from dotenv import load_dotenv
from openai import OpenAI
from anthropic import Anthropic

from prompts import FINANCIAL_EXTRACTION_PROMPT
from schemas import FinancialReport


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")


# ------------------------------------------------
# SAMPLE FINANCIAL REPORT
# ------------------------------------------------

financial_report = """
Company: ABC Technologies

Revenue: INR 50,00,000
Operating Expenses: INR 30,00,000
Net Profit: INR 12,00,000
Total Assets: INR 80,00,000
Total Liabilities: INR 35,00,000
"""


def build_prompt(report_text):

    return FINANCIAL_EXTRACTION_PROMPT.format(
        report_text=report_text
    )


# ------------------------------------------------
# OPENAI GPT INTEGRATION
# ------------------------------------------------

def analyze_with_gpt(report_text):

    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is missing.")

    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = build_prompt(report_text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You extract financial information accurately. "
                    "Return valid JSON only."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={"type": "json_object"},
        temperature=0
    )

    result = response.choices[0].message.content

    return json.loads(result)


# ------------------------------------------------
# ANTHROPIC CLAUDE INTEGRATION
# ------------------------------------------------

def analyze_with_claude(report_text):

    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is missing.")

    client = Anthropic(api_key=ANTHROPIC_API_KEY)

    prompt = build_prompt(report_text)

    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": (
                    prompt
                    + "\n\nReturn only a valid JSON object. "
                    + "Do not include Markdown code fences."
                )
            }
        ]
    )

    result = response.content[0].text

    return json.loads(result)


# ------------------------------------------------
# VALIDATE OUTPUT
# ------------------------------------------------

def validate_financial_data(data):

    report = FinancialReport.model_validate(data)

    return report.model_dump()


# ------------------------------------------------
# MAIN APPLICATION
# ------------------------------------------------

def main():

    print("FINANCIAL REPORT")
    print(financial_report)

    print("\nChoose model:")
    print("1. GPT")
    print("2. Claude")

    choice = input("Enter choice (1 or 2): ").strip()

    try:

        if choice == "1":
            result = analyze_with_gpt(financial_report)

        elif choice == "2":
            result = analyze_with_claude(financial_report)

        else:
            print("Invalid selection.")
            return

        validated_data = validate_financial_data(result)

        print("\nVALIDATED FINANCIAL DATA")

        print(
            json.dumps(
                validated_data,
                indent=4
            )
        )

        with open(
            "financial_report_output.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                validated_data,
                file,
                indent=4
            )

        print("\nOutput saved successfully.")

    except Exception as error:

        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
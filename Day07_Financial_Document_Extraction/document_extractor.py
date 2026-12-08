from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).parent
DOCUMENTS_DIR = BASE_DIR / "documents"
OUTPUT_DIR = BASE_DIR / "output"

DOCUMENTS_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)


def create_sample_documents():
    transactions = pd.DataFrame([
        {
            "date": "2026-12-01",
            "symbol": "ABC",
            "asset_type": "Equity",
            "quantity": 10,
            "price": 150,
            "amount": 1500
        },
        {
            "date": "2026-12-02",
            "symbol": "XYZ",
            "asset_type": "Equity",
            "quantity": 5,
            "price": 190,
            "amount": 950
        },
        {
            "date": "2026-12-03",
            "symbol": "FUND1",
            "asset_type": "Mutual Fund",
            "quantity": 20,
            "price": 125,
            "amount": 2500
        }
    ])

    portfolio = pd.DataFrame([
        {
            "asset": "ABC",
            "market_value": 1500
        },
        {
            "asset": "XYZ",
            "market_value": 950
        },
        {
            "asset": "FUND1",
            "market_value": 2500
        }
    ])

    excel_path = DOCUMENTS_DIR / "sample_financial_data.xlsx"

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        transactions.to_excel(
            writer,
            sheet_name="Transactions",
            index=False
        )

        portfolio.to_excel(
            writer,
            sheet_name="Portfolio",
            index=False
        )

    report_text = """
    FINANCIAL PORTFOLIO REPORT

    Reporting Date: 07 December 2026

    Investor Portfolio Summary

    Total Investment: INR 4500
    Current Portfolio Value: INR 4950
    Total Profit: INR 450

    Asset Allocation:
    ABC Equity: INR 1500
    XYZ Equity: INR 950
    FUND1 Mutual Fund: INR 2500

    Report Status: Sample Educational Report
    """

    text_path = DOCUMENTS_DIR / "financial_report.txt"
    text_path.write_text(report_text, encoding="utf-8")

    print("Sample Excel and text documents created.")
    print(excel_path)
    print(text_path)


if __name__ == "__main__":
    create_sample_documents()

def extract_excel_data():
    excel_path = DOCUMENTS_DIR / "sample_financial_data.xlsx"

    transactions = pd.read_excel(
        excel_path,
        sheet_name="Transactions"
    )

    portfolio = pd.read_excel(
        excel_path,
        sheet_name="Portfolio"
    )

    transactions["date"] = pd.to_datetime(
        transactions["date"],
        errors="coerce"
    )

    numeric_columns = [
        "quantity",
        "price",
        "amount"
    ]

    for column in numeric_columns:
        transactions[column] = pd.to_numeric(
            transactions[column],
            errors="coerce"
        )

    transactions = transactions.dropna(
        subset=["date", "symbol", "quantity", "price", "amount"]
    )

    print("\nEXTRACTED TRANSACTIONS")
    print(transactions)

    print("\nEXTRACTED PORTFOLIO")
    print(portfolio)

    transactions.to_csv(
        OUTPUT_DIR / "extracted_transactions.csv",
        index=False
    )

    portfolio.to_csv(
        OUTPUT_DIR / "extracted_portfolio.csv",
        index=False
    )

    return transactions, portfolio

import fitz


def extract_pdf_text(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    extracted_pages = []

    with fitz.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text")

            extracted_pages.append({
                "page": page_number,
                "text": page_text
            })

    return extracted_pages

def create_sample_pdf():
    pdf_path = DOCUMENTS_DIR / "financial_report.pdf"

    report = """
    FINANCIAL PORTFOLIO REPORT

    Reporting Date: 07 December 2026

    Total Investment: INR 4500
    Current Portfolio Value: INR 4950
    Total Profit: INR 450

    Asset Allocation:
    ABC Equity: INR 1500
    XYZ Equity: INR 950
    FUND1 Mutual Fund: INR 2500
    """

    with fitz.open() as document:
        page = document.new_page()
        page.insert_textbox(
            fitz.Rect(50, 50, 550, 750),
            report,
            fontsize=12
        )
        document.save(pdf_path)

    print(f"Sample PDF created: {pdf_path}")

def process_pdf():
    pdf_path = DOCUMENTS_DIR / "financial_report.pdf"

    pages = extract_pdf_text(pdf_path)

    full_text = "\n".join(
        page["text"] for page in pages
    )

    output_path = OUTPUT_DIR / "extracted_pdf_text.txt"

    output_path.write_text(
        full_text,
        encoding="utf-8"
    )

    print("\nEXTRACTED PDF TEXT")
    print(full_text)

    return full_text

import re


def extract_financial_metrics(text):
    patterns = {
        "total_investment": r"Total Investment:\s*INR\s*([\d,]+)",
        "portfolio_value": r"Current Portfolio Value:\s*INR\s*([\d,]+)",
        "total_profit": r"Total Profit:\s*INR\s*([\d,]+)"
    }

    results = {}

    for metric, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            results[metric] = float(
                match.group(1).replace(",", "")
            )
        else:
            results[metric] = None

    return results

def main():
    create_sample_documents()
    create_sample_pdf()

    print("\n========== EXCEL EXTRACTION ==========")
    extract_excel_data()

    print("\n========== PDF EXTRACTION ==========")
    pdf_text = process_pdf()

    print("\n========== FINANCIAL METRICS ==========")
    metrics = extract_financial_metrics(pdf_text)

    print(metrics)

    metrics_df = pd.DataFrame(
        [metrics]
    )

    metrics_df.to_csv(
        OUTPUT_DIR / "financial_metrics.csv",
        index=False
    )

    print("\nDocument extraction completed.")


if __name__ == "__main__":
    main()


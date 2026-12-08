# Day 7: Financial PDF and Excel Extraction

## What you will learn

This lesson builds a program that reads information from Excel workbooks and text-based PDF reports, cleans it, finds a few financial amounts, and saves the results as files.

Think of the program as a careful reader:

1. It creates example documents.
2. It opens Excel sheets and PDF pages.
3. It turns what it reads into data Python can work with.
4. It checks and cleans the data.
5. It saves the results so another program can use them.

All example information is fictional and for learning only.

## Important terms in simple language

| Term | Simple explanation |
|---|---|
| PDF | A document designed to look similar on different screens |
| Text-based PDF | A PDF whose words are stored as selectable text |
| Scanned PDF | A PDF made from page images; software needs OCR to recognize its words |
| OCR | Technology that recognizes text in an image |
| Worksheet | One tab inside an Excel workbook |
| DataFrame | A table of rows and columns in Pandas |
| Regular expression (regex) | A pattern used to find text with a predictable shape |
| Validation | Checking that extracted information makes sense |

PyMuPDF can extract text that is stored in a PDF, but the lesson does not perform OCR on scanned pages. The regex examples can find amounts only when the report uses the expected labels and format. Real documents need careful checking against their original pages.

## Today's plan

| Time | Activity |
|---:|---|
| 30 minutes | Learn how PDF and Excel files store information |
| 30 minutes | Extract text from a PDF |
| 35 minutes | Read and clean Excel sheets |
| 50 minutes | Build the extraction pipeline |
| 35 minutes | Practise interview questions and assignments |

## Create and run the project

Create a folder named `Day07_Financial_Document_Extraction` and add `document_extractor.py` and `requirements.txt`. The program creates the `documents` and `output` folders and generates sample files for you.

Put these dependencies in `requirements.txt`:

```text
pandas
openpyxl
pymupdf
```

Install them and run the completed script in the VS Code terminal:

```powershell
python -m pip install -r requirements.txt
python .\document_extractor.py
```

The output folder should contain cleaned Excel data as CSV, text extracted from the PDF, and a CSV containing the financial metrics it found.

## How to study

1. Follow the source lesson in order and add each code section where it says.
2. Run the document-generation step to create the sample workbook and text report.
3. See how the program reads separate Excel worksheets and PDF pages.
4. Check the extracted metrics against the sample report yourself.
5. Try the assignment and explain why extracted numbers must be validated.

The original lesson and all its code examples are preserved below unchanged.

Day 7 — Financial PDF and Excel Extraction
Goal: Build a Python document-processing pipeline that extracts financial information from PDF and Excel files, cleans the data, and prepares it for financial analysis.
Study time: 3 hours
Tools: Python, Pandas, OpenPyXL, PyMuPDF, Streamlit (optional)
This is directly relevant to the FinTech role because the job involves extracting financial statements, investment information, and reports from PDF and Excel documents.
1. Three-hour schedule
Time	Activity
0:00–0:30	Understand PDF and Excel extraction
0:30–1:00	Extract text from financial PDFs
1:00–1:35	Extract and clean Excel data
1:35–2:25	Build a document extraction pipeline
2:25–3:00	Interview questions and assignment
2. Understand the document formats
PDF extraction
Financial PDFs can contain:
•	Account statements
•	Portfolio statements
•	Mutual fund reports
•	Annual reports
•	Balance sheets
•	Profit and loss statements
•	Cash flow statements
There are two common PDF types:
PDF type	Extraction approach
Text-based PDF	Extract text directly using PyMuPDF
Scanned PDF	Use OCR to recognize text from images
For scanned documents, text extraction alone may return empty results. OCR is required.
Excel extraction
Financial Excel files commonly contain:
•	Transaction records
•	Portfolio holdings
•	Asset allocation
•	Monthly returns
•	Income and expenses
Pandas provides read_excel() to load worksheets into DataFrames.
3. Create the project
Create this folder structure in VS Code:
Day07_Financial_Document_Extraction/
│
├── documents/
│   ├── financial_report.txt
│   └── sample_financial_data.xlsx
│
├── output/
│
├── document_extractor.py
└── requirements.txt
For today's exercise, we will generate the Excel file using Python. You do not need to create it manually.
In requirements.txt:
pandas
openpyxl
pymupdf
Install:
python -m pip install -r requirements.txt
4. Generate sample financial documents
Create document_extractor.py.
First, add this code to generate a sample Excel workbook and a text-based financial report:
</>Python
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


Run:
python document_extractor.py
You should now see two files inside documents.
5. Add Excel extraction
Now add this function below create_sample_documents():
</>Python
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


This function:
1.	Opens the Excel workbook.
2.	Reads two separate worksheets.
3.	Converts date and numeric columns.
4.	Removes records with missing required values.
5.	Exports cleaned data to CSV.
6. Add PDF extraction
Add the following function:
</>Python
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


PyMuPDF extracts text from text-based PDFs.
Let's create a sample PDF so you can test it. Add this function:
</>Python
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


Add this function to extract and save the PDF content:
</>Python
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


7. Extract financial figures from PDF text
Extracting text is only the first step. We also need to identify useful financial values.
Add:
</>Python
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


This uses regular expressions to identify financial amounts.
For our sample report, the expected values are:
Metric	Extracted value
Total investment	₹4,500
Portfolio value	₹4,950
Total profit	₹450
Important: Regex extraction works only when the document follows a predictable format. Real financial statements often have inconsistent layouts, tables, footnotes, and multiple currencies. For production systems, use document-specific parsing, table extraction, validation, and sometimes LLM-assisted extraction.
8. Final execution function
At the bottom of your file, replace the existing execution block with:
</>Python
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


Run:
python document_extractor.py
Your output folder should contain:
output/
│
├── extracted_transactions.csv
├── extracted_portfolio.csv
├── extracted_pdf_text.txt
└── financial_metrics.csv
9. Important production considerations
For the FinTech role, be prepared to discuss these issues:
Problem	Possible solution
Scanned PDF	OCR
Tables split across pages	Table-aware extraction
Different date formats	Date normalization
Missing financial values	Validation and exception reporting
Different currencies	Explicit currency conversion with source and date
Duplicate transactions	Unique identifiers and deduplication rules
Incorrect LLM output	Schema validation and reconciliation
Confidential documents	Access control, encryption, and secure storage
A financial document pipeline should preserve source information, page numbers, and extraction confidence so an analyst can verify results.
10. Interview questions
Try answering aloud:
1.	How do you extract data from a PDF using Python?
2.	What is the difference between text-based and scanned PDFs?
3.	How does Pandas read Excel files?
4.	How would you extract multiple worksheets?
5.	What is OCR?
6.	What is regular expression-based extraction?
7.	Why is validation important when extracting financial data?
8.	How would you handle a financial statement with an inconsistent layout?
9.	Why should extracted financial figures be reconciled with their source document?
10.	How would you use an LLM to extract structured information from financial reports?
11. Day 7 assignment
Complete these five tasks:
•	Add a new worksheet called Monthly Returns.
•	Extract the worksheet and save it as CSV.
•	Add a new financial metric called total_income to the sample PDF.
•	Extract total_income using a regular expression.
•	Save all extracted financial metrics into one CSV file.
Stretch task: Add a validation rule that checks:
\[ \text{Profit}=\text{Portfolio Value}-\text{Investment} \]
If the extracted figures do not match, print a warning.
Day 7 completion checklist
•	Excel extraction works.
•	PDF text extraction works.
•	Financial figures are extracted using regex.
•	Extracted data is saved to CSV.
•	I understand OCR and document validation.
•	I can explain the difference between document extraction and structured data extraction.
When you finish, send “Day 7 completed” or paste your error message.
Next: Day 8 — GPT, Claude, LLM APIs and Prompt Engineering, where we will start integrating AI into the financial document workflow.

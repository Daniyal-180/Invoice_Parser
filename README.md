# 🧾 Invoice Data Extractor

A **Python-based Invoice Data Extraction** tool that automatically extracts structured information from **PDF invoices** using [pdfplumber](https://github.com/jsvine/pdfplumber) and **Regular Expressions (Regex)**.

This tool supports:
- Single-invoice PDFs 📄 (one invoice per file)
- Multi-invoice PDFs 📚 (one invoice per page)

Each invoice is converted into a clean, structured Python dictionary for further use or integration with databases, APIs, or dashboards.

---

## 🚀 Features

✅ Extracts text accurately from machine-readable PDF invoices  
✅ Automatically parses **multiple invoices** (one per page)  
✅ Captures key fields like **company info, invoice number, billing info, items, and totals**  
✅ Handles optional fields such as **discount, tax, payment, and balance due**  
✅ Outputs cleanly formatted data ready for storage or export  
✅ Detects and reports **image-based pages** (non-text invoices)

---

## 🧰 Technologies Used

| Component | Purpose |
|------------|----------|
| **Python 3.10+** | Core programming language |
| **pdfplumber** | Extracts text content from PDF files |
| **re (regex)** | Pattern matching and data extraction |
| **os** | File path and system operations |

---

## 📁 Project Structure

invoice_parser/
│
├── invoices/
│ ├── single_invoice.pdf
│ ├── multi_invoices.pdf
│
├── invoice_parser.py # Main script
├── requirements.txt

---

## ⚙️  Clone the Repository

```bash
git clone https://github.com/Daniyal-180/Invoice-Parser.git

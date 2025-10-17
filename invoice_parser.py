import pdfplumber
import re
import os

pdf_path = r"invoices/invoices.pdf"

if not os.path.exists(pdf_path):
    raise FileNotFoundError(f"PDF not found at: {pdf_path}")


def parse_invoice(text):
    data = {}

    # --- Company Info ---
    company_pattern = re.search(r"(?P<name>.+?)\n(?P<address>.+?)\n\s*(?P<city>[\w\s,]+?\d{5})\n(?P<email>\S+)", text)
    if company_pattern:
        data["company"] = {
            "name": company_pattern.group("name").strip(),
            "address": f"{company_pattern.group('address').strip()}, {company_pattern.group('city').strip()}",
            "email": company_pattern.group("email").strip()
        }

    # --- Invoice Info ---
    invoice_info = re.search(
        r"INVOICE #\s*(\d+).*?DATE\s*([\d/]+).*?DUE DATE\s*([\d/]+).*?TERMS\s*([A-Za-z0-9 ]+)",
        text, re.S
    )
    if invoice_info:
        data["invoice"] = {
            "number": invoice_info.group(1),
            "date": invoice_info.group(2),
            "due_date": invoice_info.group(3),
            "terms": invoice_info.group(4).strip()
        }

    # --- Bill To Info ---
    bill_to = re.search(r"BILL TO\s+INVOICE #.*?\n(.*?)\n(.*?)\n(.*?)\n(.*?)\n", text, re.S)
    if bill_to:
        clean = lambda s: re.sub(
            r"(DATE\s*\d{1,2}/\d{1,2}/\d{4}|DUE DATE\s*\d{1,2}/\d{1,2}/\d{4}|TERMS\s*[A-Za-z0-9 ]+|INVOICE #\s*\d+)",
            "", s).strip()

        name = clean(bill_to.group(1))
        company = clean(bill_to.group(2))
        address_line1 = clean(bill_to.group(3))
        address_line2 = clean(bill_to.group(4))
        full_address = f"{address_line1}, {address_line2}".strip(", ")

        data["bill_to"] = {
            "name": name,
            "company": company,
            "address": full_address
        }

    # --- Items ---
    items = []
    item_lines = re.findall(r"(.+?)\s+(\d+(?:\.\d+)?)\s+([\d.,]+)\s+([\d.,]+)", text)
    for item in item_lines:
        service_desc, qty, rate, amt = item
        items.append({
            "service_description": str(service_desc).strip(),
            "qty": str(qty),
            "rate": str(rate),
            "amount": str(amt)
        })
    data["items"] = items

    # --- Summary ---
    summary = {}
    subtotal = re.search(r"SUBTOTAL\s+([\d.,]+)", text)
    discount = re.search(r"DISCOUNT[^\d-]*\d+%[^\d-]*(-?[\d.,]+)", text)
    tax = re.search(r"TAX\s*\([^)]*\)\s*([\d.,]+)", text)
    total = re.search(r"TOTAL\s+([\d.,]+)", text)
    payment = re.search(r"PAYMENT\s+([\d.,]+)", text)
    balance = re.search(r"BALANCE DUE\s+(\$[\d.,]+)", text)

    if subtotal:
        summary["subtotal"] = str(subtotal.group(1))
    if discount:
        summary["discount"] = str(discount.group(1))
    if tax:
        summary["tax"] = str(tax.group(1))
    if total:
        summary["total"] = str(total.group(1))
    if payment:
        summary["payment"] = str(payment.group(1))
    if balance:
        summary["balance_due"] = str(balance.group(1))
    data["summary"] = summary

    return data


# --- Main: Extract all invoices ---
invoices = []

with pdfplumber.open(pdf_path) as pdf:
    for page_no, page in enumerate(pdf.pages, start=1):
        extracted = page.extract_text()
        if extracted:
            print(f"\n✅ Extracting Invoice from Page {page_no}...")
            invoice_data = parse_invoice(extracted)
            invoices.append(invoice_data)
        else:
            print(f"⚠️ Page {page_no} has no text (maybe image-based).")

# --- Display results ---
for i, inv in enumerate(invoices, start=1):
    print(f"\n================= 🧾 INVOICE {i} =================")
    print(inv)
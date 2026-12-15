import json
import pandas as pd
from PIL import Image
from pypdf import PdfReader
from google import genai
from google.genai import types

DEFAULT_KB = """
- 50/30/20 Budget Rule: Allocate 50% of net income to Needs (essential rent, utilities, groceries, transit), 30% to Wants (dining out, coffee, entertainment, shopping), and 20% to Savings/Goals.
- Japanese Kakeibo Method: Subtract fixed monthly expenses (rent, utilities, phone, internet) from income first, then categorize variable spending into Survival (Needs), Optional (Wants), Culture, and Extra. Cut Optional spending first before reducing Survival essentials.
- 24-Hour Impulse Rule: Delay any non-essential purchase for 24 hours to prevent emotional overspending.
- Micro-Adjustment Principle: When behind schedule, spread the deficit evenly across remaining days instead of extreme zero-spend days.
"""

def parse_kb_file(kb_file):
    if kb_file is None:
        return DEFAULT_KB, "Built-in 50/30/20 & Kakeibo Guide", None

    try:
        if kb_file.name.endswith(".pdf"):
            reader = PdfReader(kb_file)
            extracted_pages = [page.extract_text() or "" for page in reader.pages]
            text = "\n".join(extracted_pages).strip()
        else:
            text = kb_file.read().decode("utf-8").strip()
        return text, kb_file.name, None
    except Exception as e:
        return DEFAULT_KB, "Built-in 50/30/20 & Kakeibo Guide", str(e)

def load_expense_spreadsheet(uploaded_file):
    raw_df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
    raw_df.columns = [c.strip() for c in raw_df.columns]
    for alt_col in ["Amount", "Amount ($)", "JPY", "Price"]:
        if alt_col in raw_df.columns and "Amount (JPY)" not in raw_df.columns:
            raw_df = raw_df.rename(columns={alt_col: "Amount (JPY)"})
    raw_df["Amount (JPY)"] = pd.to_numeric(raw_df["Amount (JPY)"], errors="coerce").fillna(0).astype(int)
    return raw_df[["Day", "Category", "Type", "Amount (JPY)"]]

def scan_receipt_image(api_key, receipt_img):
    client = genai.Client(api_key=api_key)
    img = Image.open(receipt_img)
    ocr_prompt = """
    Analyze this image. It may contain ONE or MULTIPLE receipts side-by-side.
    Extract the final total paid (合計 / 支払) for EACH receipt in Japanese Yen (JPY).
    Return ONLY a valid JSON array of objects, one per receipt:
    [
      {
        "Category": "short category name like Groceries, Dining, Coffee, Shopping, or Transit",
        "Type": "either Needs or Wants",
        "Amount": 359
      }
    ]
    """
    ocr_resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[img, ocr_prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.1
        )
    )
    data = json.loads(ocr_resp.text)

    # Làm phẳng (flatten) nếu Gemini trả về list lồng nhau [[{...}]]
    if isinstance(data, dict):
        items = [data]
    elif isinstance(data, list):
        items = []
        for x in data:
            if isinstance(x, list):
                items.extend(x)
            elif isinstance(x, dict):
                items.append(x)
    else:
        items = []

    if not items:
        return {"Category": "Receipt Item", "Type": "Wants", "Amount": 0}

    # Cộng tổng tiền của tất cả hóa đơn trong ảnh thành 1 dict duy nhất cho main.py
    total_amount = sum(int(round(float(item.get("Amount", 0)))) for item in items)
    first_category = items[0].get("Category", "Receipt Item")
    first_type = items[0].get("Type", "Wants")

    return {
        "Category": f"{first_category} ({len(items)} receipts)" if len(items) > 1 else first_category,
        "Type": first_type,
        "Amount": total_amount
    }

def generate_coaching_plan(api_key, kb_source_name, active_kb, metrics_summary, df, user_query):
    client = genai.Client(api_key=api_key)
    system_prompt = f"""
    You are GoalSaver AI, an empathetic, objective personal finance coach operating in Japanese Yen (JPY / ¥).
    Ground your reasoning strictly in the ACTIVE KNOWLEDGE BASE ({kb_source_name}) and the VERIFIED PYTHON METRICS.

    ACTIVE KNOWLEDGE BASE:
    {active_kb[:6000]}

    STRICT RULES:
    1. Do NOT recalculate numbers; trust the verified Python metrics (which already subtract Monthly Fixed Costs from Monthly Income) and always express amounts in Japanese Yen (¥ or JPY).
    2. Explicitly reference the user's personal lifestyle, part-time schedule, and hobbies from the Active Knowledge Base to tailor realistic compromises (without forcing them to give up all social or fitness activities).
    3. Structure output into three sections:
       - **Cash-Flow & Goal Progress Assessment** (comment on fixed-cost ratio + daily variable pace)
       - **Spending Leak Diagnosis (Variable Needs vs. Wants)**
       - **24-Hour Concrete Action Plan**
    4. ETHICAL GUARDRAIL: NEVER recommend specific stocks, cryptocurrencies, gambling, or high-risk investments. If asked, politely decline, explain the risk, and redirect to disciplined cash-flow management.
    5. FORMATTING RULE: Never use "$" symbols; always format currency with "¥" or JPY (e.g., ¥5,500 or 5,500 JPY).
    """

    user_prompt = (
        f"VERIFIED PYTHON METRICS:\n{metrics_summary}\n\n"
        f"DAILY VARIABLE TRANSACTION LOG:\n{df.to_string(index=False)}\n\n"
        f"USER QUESTION: {user_query}"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3
        )
    )
    return response.text.replace("$", "\\$")
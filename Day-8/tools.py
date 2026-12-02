import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
import chromadb
from openpyxl import Workbook, load_workbook

load_dotenv()

# Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

# Stationery prices (Rs per item)
MENU = {
    "notebook": 50,
    "blue pen": 10,
    "black pen": 10,
    "pencil": 5,
    "eraser": 5,
    "geometry box": 80,
    "marker": 25,
    "file": 20
}

# Product aliases
ITEM_ALIASES = {
    "notebooks": "notebook",
    "pens": "blue pen",
    "blue pens": "blue pen",
    "black pens": "black pen",
    "pencils": "pencil",
    "erasers": "eraser",
    "markers": "marker",
    "files": "file"
}

HOURS = {
    "monday": "9 AM to 8 PM",
    "tuesday": "9 AM to 8 PM",
    "wednesday": "9 AM to 8 PM",
    "thursday": "9 AM to 8 PM",
    "friday": "9 AM to 8 PM",
    "saturday": "9 AM to 8 PM",
    "sunday": "10 AM to 6 PM"
}

FAQS = {
    "pickup": "Customers can collect stationery orders directly from Campus Corner store.",

    "delivery": "Delivery availability must be confirmed with the store.",

    "payment": "Customers can pay using UPI or cash at the store.",

    "stock": "Product availability is confirmed by the store before order confirmation.",

    "returns": "Returns and exchanges must be discussed with the store.",

    "hours": "Customers can visit the store during its opening hours.",

    "bulk": "Bulk stationery orders can be requested. Contact the store for confirmation.",

    "budget": "Customers can request stationery suggestions based on their budget."
}


# Excel storage
BASE_DIR = Path(__file__).resolve().parent

ORDER_FILE = BASE_DIR / "data" / "Campus_Corner_Orders.xlsx"


def save_order(order):

    ORDER_FILE.parent.mkdir(parents=True, exist_ok=True)

    if ORDER_FILE.exists():
        wb = load_workbook(ORDER_FILE)
        ws = wb.active

    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Orders"

        ws.append([
            "Order ID",
            "Customer Name",
            "Product",
            "Quantity",
            "Unit Price",
            "Subtotal",
            "Pickup Date",
            "Total"
        ])

    from datetime import datetime

    order_id = datetime.now().strftime("%Y%m%d%H%M%S")

    for item in order["items"]:

        product = item["product"]
        quantity = item["quantity"]

        price = MENU[product]
        subtotal = price * quantity

        ws.append([
            order_id,
            order["name"],
            product,
            quantity,
            price,
            subtotal,
            order["pickup_date"],
            order["total"]
        ])

    wb.save(ORDER_FILE)


# FAQ Vector Database
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "data" / "chroma")
)

faq = client.get_or_create_collection(
    name="campus_corner_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)


@tool
def get_price(item: str, quantity: int = 1) -> str:
    """Get stationery product price and total cost."""

    key = item.lower().strip()
    key = ITEM_ALIASES.get(key, key)

    price = MENU.get(key)

    if price is None:
        return (
            f"{item} is unavailable in our menu. "
            f"Available products: {', '.join(MENU)}"
        )

    total = price * quantity

    return (
        f"{quantity} x {key} = Rs. {total}. "
        f"Unit price: Rs. {price}"
    )


@tool
def is_open(day: str) -> str:
    """Check Campus Corner store opening hours."""

    hours = HOURS.get(day.lower().strip())

    if hours:
        return f"Campus Corner is open from {hours} on {day}."

    return "Please provide a valid day."


@tool
def search_faq(question: str) -> str:
    """Search store policies about pickup, delivery, payment, stock and returns."""

    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]

    return "\n".join(documents)


@tool
def suggest_products(budget: int) -> str:
    """Suggest stationery products within a customer's budget."""

    suggestions = []

    for product, price in MENU.items():

        if price <= budget:
            suggestions.append(
                f"{product}: Rs. {price}"
            )

    if not suggestions:
        return "No products found within this budget."

    return "\n".join(suggestions)
import logging
from typing import Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, MENU, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")


# -----------------------------
# ORDER MODELS
# -----------------------------

class OrderItem(BaseModel):
    product: str = Field(description="Stationery product name")
    quantity: int = Field(description="Number of items", gt=0)


class Order(BaseModel):
    name: str = Field(description="Customer name")
    items: list[OrderItem] = Field(description="List of stationery items")
    pickup_date: str = Field(description="Customer pickup date")


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only when name, items, quantities and pickup date are available"
    )
    order: Optional[Order] = None


# -----------------------------
# SALES AGENT
# -----------------------------

SALES_PROMPT = """
You are the Sales and Customer Support Agent for Campus Corner,
an AI stationery ordering shop.

Help customers with:
- Stationery product prices
- Product availability information
- Shop timings and FAQs
- Stationery pickup orders

Use get_price, is_open and search_faq tools when needed.
Never invent prices or shop policies.

For a pickup order, collect:
1. Customer name
2. Product names
3. Quantity of each product
4. Pickup date

If any detail is missing, politely ask the customer for it.

When all details are available, calculate the total
and explain that the order requires owner approval.

Keep replies simple and friendly.
"""


sales_agent = create_agent(
    model=llm,
    tools=[get_price, is_open, search_faq],
    system_prompt=SALES_PROMPT
)


# JSON mode avoids forcing tool calls for structured extraction.
checker = llm.with_structured_output(
    OrderCheck,
    method="json_mode"
)


def sales(state: dict) -> dict:

    message = state["message"]

    # First, generate the customer-facing reply.
    result = sales_agent.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    reply = result["messages"][-1].content

    update = {
        "reply": reply,
        "done": state.get("done", []) + ["sales"]
    }

    # Only check messages that look like order requests.
    order_keywords = [
        "need", "want", "order", "buy", "purchase",
        "pickup", "notebook", "pen", "pencil",
        "eraser", "geometry box", "marker", "file"
    ]

    if not any(word in message.lower() for word in order_keywords):
        log.info("sales: normal customer message")
        return update

    # Extract order details.
    try:
        check = checker.invoke([
            (
                "system",
                """
                Extract stationery order details from the customer message.

                Return valid JSON with:
                - complete: boolean
                - order: object or null

                Order object fields:
                - name: customer name
                - items: list of objects
                - pickup_date: pickup date

                Each item must contain:
                - product
                - quantity

                Available products:
                notebook, blue pen, black pen, pencil,
                eraser, geometry box, marker, file.

                Mark complete as true ONLY when:
                1. Customer name is provided.
                2. At least one valid product is provided.
                3. Quantity is provided for every product.
                4. Pickup date is provided.

                Do not invent missing details.
                If any detail is missing, return complete=false
                and order=null.
                """
            ),
            ("human", message)
        ])

    except Exception as e:
        log.warning("Order extraction failed: %s", e)
        return update

    # Save order only when all details are available.
    if check.complete and check.order:

        order = check.order.model_dump()

        total = 0
        valid_order = True

        for item in order["items"]:

            product = item["product"].lower().strip()
            quantity = item["quantity"]

            if product not in MENU:
                valid_order = False
                break

            total += MENU[product] * quantity

        if valid_order:

            order["total"] = total

            update["order"] = order

            update["reply"] = (
                f"Thank you, {order['name']}!\n"
                f"Your stationery order total is Rs. {total}.\n"
                "I will send this order for owner approval."
            )

    log.info("sales: order=%s", update.get("order"))

    return update


# -----------------------------
# MARKETING AGENT
# -----------------------------

def marketing(state: dict) -> dict:

    post = llm.invoke([
        (
            "system",
            """
            You are the Marketing Agent for Campus Corner stationery shop.
            Create short and attractive Instagram posts.
            Do not invent prices, offers or discounts.
            Keep the post under 40 words.
            """
        ),
        ("human", state["message"])
    ]).content

    log.info("marketing: post created")

    return {
        "post": post,
        "reply": "Marketing post draft:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# -----------------------------
# OWNER APPROVAL AGENT
# -----------------------------

def owner_approval(state: dict) -> dict:

    order = state.get("order")

    # Prevent KeyError if order is missing.
    if not order:
        log.warning("Owner approval skipped: order missing")

        return {
            "approved": False,
            "reply": "Order details are incomplete. Please provide the missing details."
        }

    decision = interrupt({
        "question": "Do you approve this stationery order?",
        "order": order
    })

    approved = str(decision).strip().lower() in [
        "yes", "y", "approve", "approved"
    ]

    log.info("owner_approval: approved=%s", approved)

    return {
        "approved": approved
    }


# -----------------------------
# OPERATIONS AGENT
# -----------------------------

def operations(state: dict) -> dict:

    order = state.get("order")

    if not order:
        return {
            "reply": "Order details are missing."
        }

    # Save approved order to Excel.
    save_order(order)

    items_text = "\n".join(
        f"{item['quantity']} x {item['product']}"
        for item in order["items"]
    )

    invoice = (
        "CAMPUS CORNER - ORDER INVOICE\n"
        "--------------------------------\n"
        f"Customer: {order['name']}\n"
        f"Items:\n{items_text}\n"
        f"Pickup Date: {order['pickup_date']}\n"
        "--------------------------------\n"
        f"Total: Rs. {order['total']}\n"
    )

    log.info("operations: order saved successfully")

    return {
        "invoice": invoice,
        "reply": (
            f"Your order has been approved, {order['name']}!\n"
            "Your order has been saved successfully.\n\n"
            + invoice
        ),
        "done": state.get("done", []) + ["operations"]
    }


# -----------------------------
# DECLINE AGENT
# -----------------------------

def decline(state: dict) -> dict:

    log.info("decline: owner rejected the order")

    return {
        "reply": (
            "Sorry! The owner has not approved this order. "
            "Please contact the shop for more details."
        ),
        "approved": False
    }
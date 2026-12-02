import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log"),
        logging.StreamHandler()
    ]
)

from team import graph


print("\n====================================")
print("   CAMPUS CORNER - AI AGENT TEAM")
print("====================================")

print("""
Welcome to Campus Corner!

Customer: Ask about stationery, prices and orders.

Owner: Request marketing posts.

Type 'quit' to exit.
""")


while True:

    msg = input("\n> ").strip()

    if msg.lower() == "quit":
        break

    if not msg:
        continue

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        },
        "recursion_limit": 15
    }

    try:

        result = graph.invoke(
            {
                "message": msg,
                "done": []
            },
            config
        )

        # Owner approval
        if "__interrupt__" in result:

            order = result["__interrupt__"][0].value["order"]

            print("\nOWNER APPROVAL REQUIRED")

            print("Customer:", order["name"])

            for item in order["items"]:

                print(
                    item["product"],
                    "x",
                    item["quantity"]
                )

            print("Pickup Date:", order["pickup_date"])

            print("Total: Rs.", order["total"])

            answer = input(
                "\nApprove order? (yes/no): "
            ).strip().lower()

            while answer not in ("yes", "no"):

                answer = input(
                    "Enter yes or no: "
                ).strip().lower()

            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBot:", result["reply"])

    except GraphRecursionError:

        print(
            "Bot: Sorry, the request took longer than expected."
        )

    except Exception:

        logging.getLogger("team").exception("Application error")

        print(
            "Bot: Something went wrong. Please try again."
        )
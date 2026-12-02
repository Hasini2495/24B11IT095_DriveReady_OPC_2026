# Campus Corner – AI Stationery Order Agent

## Objective

Build an AI-powered stationery ordering assistant using LangChain, Groq and LangGraph. The assistant understands customer requests, extracts order details, calculates prices and saves confirmed orders into an Excel file.

## How It Works

1. **Understand Customer Requests:** Groq LLM extracts customer names, stationery products, quantities and pickup dates.
2. **Validate Orders:** Pydantic validates the extracted order information.
3. **Handle Missing Information:** The agent asks customers for missing details.
4. **Calculate Prices:** Python calculates individual product prices and the total order amount.
5. **Prepare Order Summary:** LangGraph generates a complete order summary.
6. **Customer Confirmation:** The workflow pauses and asks the customer to confirm the order.
7. **Save Orders:** Confirmed orders are stored in an Excel workbook. Cancelled orders are not saved.

## Project Files

| File | Purpose |
|---|---|
| `app.py` | Runs the customer interaction in the terminal. |
| `graph.py` | Defines the LangGraph agent workflow. |
| `tools.py` | Configures Groq, stationery prices and Excel storage. |
| `requirements.txt` | Contains required Python dependencies. |
| `.env` | Stores the Groq API key. |

## Stationery Menu

| Product | Price |
|---|---:|
| Notebook | ₹50 |
| Blue Pen | ₹10 |
| Black Pen | ₹10 |
| Pencil | ₹5 |
| Eraser | ₹5 |
| Geometry Box | ₹80 |
| Marker | ₹25 |
| File | ₹20 |

## Technologies

- Python
- LangChain
- LangGraph
- Groq LLM – GPT-OSS-20B
- Pydantic
- OpenPyXL
- Excel

## How to Run

1. Open the DAY-7 folder in VS Code.
2. Create a `.env` file and configure your Groq API key.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Enter your stationery order in the terminal.
6. Provide any missing information requested by the agent.
7. Review the order summary and confirm it.

## Order Storage

Confirmed orders are automatically stored in:

`data/Campus_Corner_Orders.xlsx`

The Excel workbook is created automatically when the first confirmed order is placed.

Only customer-confirmed orders are saved.

## Key Features

- Natural language order understanding.
- Structured information extraction.
- Conversation memory.
- Automatic price calculation.
- Missing information detection.
- Customer confirmation workflow.
- Conditional routing using LangGraph.
- Excel-based order management.
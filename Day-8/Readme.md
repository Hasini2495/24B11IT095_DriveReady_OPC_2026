# Campus Corner – Multi-Agent AI Stationery Assistant

## Overview

Campus Corner is a multi-agent AI assistant designed for a stationery store using LangGraph, LangChain and Groq.

The system uses a Supervisor Agent to coordinate different worker agents for customer support, stationery orders, marketing and order management.

## Architecture

The project consists of four main components:

### 1. Supervisor Agent
- Understands incoming requests.
- Identifies whether the request is from a customer or store owner.
- Routes requests to the appropriate worker agent.
- Tracks completed tasks.

### 2. Sales Agent
- Answers stationery-related questions.
- Provides product prices.
- Checks store opening hours.
- Searches store FAQs.
- Suggests products based on customer budgets.
- Extracts customer order details.

### 3. Marketing Agent
- Generates promotional Instagram posts.
- Creates short advertisements.
- Uses only owner-provided product and offer information.

### 4. Operations Agent
- Processes owner-approved orders.
- Generates invoices.
- Saves confirmed orders in Excel.

### 5. Owner Approval
- Reviews customer orders.
- Approves or rejects orders before processing.

## Project Structure

| File | Description |
|---|---|
| app.py | Main application |
| team.py | Supervisor and LangGraph workflow |
| agents.py | Worker agents |
| tools.py | Tools, pricing, FAQ and Excel storage |
| requirements.txt | Dependencies |
| README.md | Documentation |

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
- Groq LLM
- GPT-OSS-120B
- ChromaDB
- Pydantic
- OpenPyXL
- Excel

## Workflow

1. Customer or owner sends a message.
2. Supervisor identifies the request.
3. Sales or Marketing agent handles the request.
4. Complete orders are forwarded for owner approval.
5. Approved orders are processed by Operations.
6. An invoice is generated.
7. Confirmed orders are stored in Excel.

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the application:

```bash
python app.py
```

## Example Prompts

### Customer Queries

- How much does a notebook cost?
- What are your store timings?
- Do you accept UPI payments?
- Suggest stationery under Rs. 100.
- Can I collect my order from the store?

### Customer Orders

- I am Ramya. I need 2 notebooks and 3 blue pens for pickup on December 5.

### Owner Requests

- Owner: Create an Instagram post about our new stationery collection.
- Owner: Write a promotional caption for geometry boxes.

## Order Management

Confirmed orders are stored in:

`data/Campus_Corner_Orders.xlsx`

Orders are saved only after owner approval.

## Important Notes

- Product prices are maintained in `tools.py`.
- Store timings and policies can be customized.
- Product availability must be verified by the store.
- The Excel workbook is created automatically when the first approved order is saved.
- ChromaDB stores the store FAQ information locally.
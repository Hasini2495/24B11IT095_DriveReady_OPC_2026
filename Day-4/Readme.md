# Day 4 – Campus Corner AI Order Agent with Excel

## Project Overview

Campus Corner AI Order Agent is an AI-powered stationery store assistant developed using Python, LangChain, and Groq.

It helps customers check product prices, know store opening hours, and place stationery pickup orders through a conversational interface.

The application collects customer details, validates order information, asks for customer confirmation, and stores confirmed orders in an Excel workbook.

## Technologies Used

- Python
- LangChain
- Groq API (GPT-OSS-20B)
- Pydantic
- OpenPyXL
- Pandas
- Jupyter Notebook

## Key Features

### 1. AI-Powered Customer Support
Provides conversational assistance for stationery-related customer queries.

### 2. Product Price Calculation
Calculates estimated prices based on the product and requested quantity.

### 3. Store Opening Hours
Provides store operating hours for different weekdays.

### 4. Order Preparation
Collects the following customer details:
- Customer name
- Product name
- Quantity
- Pickup date

### 5. Data Validation
Uses Pydantic to validate customer order information and prevent invalid quantities or unsupported products.

### 6. Customer Confirmation
Displays an order summary and requests customer confirmation before saving the order.

### 7. Excel-Based Order Management
Uses OpenPyXL to automatically create and update an Excel workbook named `Campus_Corner_Orders.xlsx`.

Confirmed orders are stored with:
- Order ID
- Customer Name
- Product
- Quantity
- Pickup Date
- Estimated Total
- Order Date

### 8. Conversation Memory
Maintains conversation history during the running notebook session to support continuous customer interactions.

## Sample Product Menu

| Product | Sample Price |
|---|---:|
| Notebook | ₹50 |
| Blue Pen | ₹10 |
| Black Pen | ₹10 |
| Pencil | ₹5 |
| Eraser | ₹5 |
| Geometry Box | ₹80 |
| Marker | ₹25 |
| File | ₹20 |

*Note: These are demonstration prices, not verified real store prices.*

## Project Structure

```text
DAY-4/
│
├── Day_4.ipynb
└── README.md
```

The Excel workbook is generated automatically when the notebook is executed.

## How to Run

1. Clone or download the repository.
2. Open the `DAY-4` folder in VS Code.
3. Open `Day_4.ipynb`.
4. Install the required Python libraries.
5. Enter your Groq API key when prompted.
6. Execute the notebook cells in order.
7. Interact with the Campus Corner AI assistant.
8. Confirm an order to save it in the Excel workbook.

## Learning Outcomes

Through this project, I learned:

- Building AI agents using LangChain.
- Integrating Groq LLMs with Python applications.
- Creating custom tools using LangChain's `@tool` decorator.
- Validating structured data using Pydantic.
- Managing Excel workbooks using OpenPyXL.
- Implementing customer confirmation before saving orders.
- Maintaining conversation history in an AI application.

## Future Enhancements

- Add product availability management.
- Support multiple products in a single order.
- Add order cancellation and modification.
- Implement persistent conversation and order storage.
- Develop a web-based customer interface.

## Important Note

This project is an educational prototype. Product prices and opening hours are sample values. Actual stock availability, prices, and pickup timings must be confirmed by the store.
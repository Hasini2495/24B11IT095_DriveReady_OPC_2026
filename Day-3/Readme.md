# Day 3 – Campus Corner Stationery Store Assistant using LangChain

## Objective

Build an AI-powered customer support chatbot for Campus Corner Stationery Store using LangChain and Groq API.

The chatbot helps customers with stationery product information, sample prices, estimated bill calculations, and in-store pickup queries.

## Technologies Used

- Python
- LangChain
- Groq API
- GPT-OSS-20B
- CSV

## Implementation

### 1. Groq LLM Integration
- Connected Groq LLM with LangChain.
- Used GPT-OSS-20B as the language model.
- Configured the model to generate consistent responses.

### 2. Prompt Templates
- Used `ChatPromptTemplate` to structure conversations.
- Created a system prompt defining the chatbot's role and responsibilities.
- Provided sample stationery product prices.

### 3. Conversation Memory
- Used `MessagesPlaceholder` to maintain conversation history.
- Stored previous customer questions and assistant responses.
- Limited conversation history to the latest 8 exchanges.

### 4. Price Information
- Created a stationery menu with sample prices.
- Enabled the chatbot to answer product price queries.
- Supported estimated total calculations for multiple products.

### 5. CSV-Based Testing
- Created a CSV file containing sample customer queries and expected prices.
- Developed a testing function to compare chatbot responses with expected prices.
- Displayed PASS, FAIL, and ERROR results.

### 6. AI Agent Demonstration
- Used LangChain's `create_agent()` to create an AI agent.
- Tested the agent with customer shopping queries.
- Demonstrated estimated bill calculations using Groq.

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

*Note: These are sample prices used for demonstration. Actual prices and availability must be confirmed by the store.*

## Sample Interaction

**Customer:**
What is the price of one notebook?

**Assistant:**
One notebook costs ₹50.

**Customer:**
I need 5 notebooks. What is the total?

**Assistant:**
The estimated total for 5 notebooks is ₹250.

## How to Run

1. Open `Day_3.ipynb` in Jupyter Notebook.
2. Install the required Python libraries.
3. Generate a Groq API key.
4. Enter the API key securely when prompted.
5. Execute all notebook cells sequentially.
6. Test the chatbot with different customer queries.
7. Run the CSV-based testing function.

## Learning Outcomes

- Understanding LangChain and LLM integration.
- Creating structured prompts using ChatPromptTemplate.
- Implementing conversation history.
- Building an interactive customer support chatbot.
- Performing automated chatbot testing using CSV files.
- Understanding basic AI agent creation using LangChain.

## Conclusion

Successfully developed a stationery store customer support assistant using LangChain and Groq. The project demonstrates prompt engineering, conversation memory, price estimation, automated testing, and basic AI agent functionality.
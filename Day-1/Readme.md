# Day 1 – Campus Corner Stationery Store Assistant & Prompt Guard

## Objective
Build an AI-powered customer support assistant for Campus Corner Stationery Store using LangChain and Groq LLM. Additionally, test a sample prompt injection using Llama Prompt Guard.

## Technologies Used
- Python
- LangChain
- Groq API
- GPT-OSS-120B
- Llama Prompt Guard

## Implementation
- Uses LangChain's `ChatGroq` to connect with the Groq LLM.
- Implements a system prompt defining the assistant's identity, responsibilities, and rules.
- Handles student queries related to stationery products and pickup orders.
- Asks for missing product quantities before proceeding with an order.
- Informs students that prices, stock availability, and pickup timings must be verified by the store.
- Uses Llama Prompt Guard to test a sample instruction-override prompt.

## Example

**Student:**

I need 5 notebooks and some blue pens. Can I collect them tomorrow morning?

**Assistant:**

The assistant asks how many blue pens the student needs and explains that the store must confirm prices, stock availability, and pickup time.

## How to Run
1. Open `DAY-1.ipynb` in Jupyter Notebook.
2. Install the required libraries.
3. Generate a Groq API key.
4. Enter the API key securely.
5. Execute all cells sequentially.
6. Test the assistant with different student queries.

## Learning Outcomes
- Understanding LLM integration using APIs.
- Working with LangChain and Groq.
- Creating effective system prompts.
- Understanding temperature settings.
- Building a basic AI-powered customer support assistant.
- Exploring prompt injection detection using Llama Prompt Guard.
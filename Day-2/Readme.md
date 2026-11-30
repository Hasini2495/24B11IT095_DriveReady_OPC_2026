# Day 2 – Interactive Campus Corner Stationery Store Chatbot

## Objective

Develop an interactive AI-powered chatbot for Campus Corner Stationery Store using the Groq API. The chatbot assists customers with stationery product enquiries, price estimates, budget-based suggestions, and in-store pickup information.

## Technologies Used

- Python
- Groq Python SDK
- GPT-OSS-20B
- JSON
- Jupyter Notebook

## Implementation

- **Groq API Integration:** Connects to the Groq API using the GPT-OSS-20B language model.
- **System Prompt:** Defines the chatbot's role, store information, product details, and response guidelines.
- **Product Price Calculator:** Implements a Python function to calculate product prices based on quantity.
- **Logging Decorator:** Uses a Python decorator to log function calls and their results.
- **Conversation Memory:** Maintains the latest eight conversation exchanges to provide context-aware responses.
- **Error Handling:** Handles API rate-limit and connection errors.
- **Interactive Chatbot:** Allows customers to continuously interact with the assistant until they enter an exit command.

## Sample Product Price List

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

*Note: These are sample prices used for demonstration.*

## Example Interaction

**Customer:**

I need 5 notebooks and 3 blue pens. How much will it cost?

**Chatbot:**

- 5 Notebooks = ₹250
- 3 Blue Pens = ₹30

Estimated Total = ₹280.

The store will confirm the final price and product availability before pickup.

## How to Run

1. Open `DAY-2.ipynb` in Jupyter Notebook or Google Colab.
2. Install the required Groq library.
3. Generate a Groq API key.
4. Enter the API key securely when prompted.
5. Execute all notebook cells sequentially.
6. Interact with the chatbot using different customer queries.
7. Type `exit` to stop the chatbot.

## Learning Outcomes

- Understanding LLM integration using the Groq API.
- Creating interactive AI-powered applications.
- Designing effective system prompts.
- Implementing conversation history and memory.
- Using Python functions and decorators.
- Handling API errors and exceptions.
- Building a basic customer-support chatbot.


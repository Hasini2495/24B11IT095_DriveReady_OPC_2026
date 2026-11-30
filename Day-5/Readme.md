# Day 5 – PDF Question Answering System using RAG

## Project Overview

This project implements a PDF Question Answering System using Retrieval-Augmented Generation (RAG).

The system extracts text from a PDF document, divides it into smaller chunks, converts the chunks into numerical embeddings, and stores them in a FAISS vector index.

When a user asks a question, the system retrieves the most relevant PDF content and sends it to the Groq LLM to generate an answer based on the document.

## Technologies Used

- **Python** – Main programming language
- **PyMuPDF** – Extracts text from PDF documents
- **Sentence Transformers** – Generates text embeddings
- **FAISS** – Stores and searches vector embeddings
- **Groq API** – Generates answers using an LLM
- **NumPy** – Handles numerical embedding arrays
- **Jupyter Notebook** – Development environment

## Model Details

- Embedding Model: `all-MiniLM-L6-v2`
- LLM: `openai/gpt-oss-20b`
- Vector Search: FAISS IndexFlatIP

## Project Workflow

1. **PDF Upload:** Provide the path of a local PDF document.
2. **Text Extraction:** Extract text from the PDF using PyMuPDF.
3. **Text Chunking:** Divide the extracted text into chunks of 500 characters with 100 characters of overlap.
4. **Embedding Generation:** Convert text chunks into vector embeddings using Sentence Transformers.
5. **Vector Storage:** Store the embeddings in a FAISS index.
6. **Context Retrieval:** Retrieve the top 3 relevant chunks based on the user's question.
7. **Answer Generation:** Send the retrieved context and question to Groq.
8. **Interactive Chat:** Allow users to ask multiple questions about the PDF.

## Project Structure

```text
DAY-5/
│
├── Day_5.ipynb
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the `DAY-5` folder in VS Code.
3. Open `Day_5.ipynb` using Jupyter Notebook.
4. Install the required dependencies:

```python
%pip install pymupdf sentence-transformers faiss-cpu groq numpy
```

5. Run the notebook cells in order.
6. Enter the local PDF file path when prompted.
7. Enter your Groq API key when requested.
8. Start asking questions about the PDF.

## Sample Interaction

**User:** What is this PDF about?

**Assistant:** Provides a response based on the relevant content retrieved from the PDF.

*The actual answer depends on the PDF document provided.*

## Key Learning Outcomes

- Understanding Retrieval-Augmented Generation (RAG).
- Extracting text from PDF documents.
- Understanding text chunking and overlapping.
- Generating embeddings using Sentence Transformers.
- Creating a vector index using FAISS.
- Retrieving relevant document context.
- Integrating Groq LLM APIs.
- Building an interactive document question-answering system.

## Important Notes

- This implementation is designed for text-based PDFs.
- Scanned PDFs requiring OCR are not supported in the current version.
- The PDF must be available locally on your computer.
- Groq API keys should be kept private and must not be uploaded to GitHub.
- Answers depend on the information available in the retrieved PDF context.

## Future Enhancements

- Support for multiple PDF documents.
- OCR support for scanned PDFs.
- Chat history and conversational memory.
- A web-based interface using Streamlit.
- Improved document retrieval and answer accuracy.

---


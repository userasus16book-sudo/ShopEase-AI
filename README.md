
# ShopEase AI – AI-Powered Customer Support Chatbot

## Project Overview

ShopEase AI is an AI-powered customer support chatbot developed for a fictional Indian e-commerce company called ShopEase.

It helps customers get information about products, orders, payments, shipping, returns, and refunds through a conversational interface.

The chatbot uses Groq AI and a BM25-based Retrieval-Augmented Generation (RAG) system to retrieve relevant information from its knowledge base before generating responses.

## Problem Statement

E-commerce customers often need quick answers about products, orders, payments, shipping, and return policies.

Traditional customer support can take time to respond.

ShopEase AI aims to provide quick and helpful responses using an AI-powered chatbot connected to a company knowledge base.

## Features

- Customer greetings and conversational support
- Product information and pricing
- Order-related support
- Payment assistance
- Return and refund policy information
- Shipping information
- Knowledge-base-based information retrieval
- BM25-based RAG implementation
- Hallucination prevention through retrieved context
- Interactive Streamlit web interface

## Technologies Used

- Python
- Streamlit
- Groq API
- Large Language Model (LLM)
- Retrieval-Augmented Generation (RAG)
- BM25 Information Retrieval
- python-dotenv

## Project Structure

```text
ShopEase-AI/
├── data/
│   ├── company_info.md
│   ├── product_catalogue.md
│   ├── shipping_policy.md
│   ├── payment_support.md
│   ├── return_refund_policy.md
│   └── faqs.md
├── services/
│   └── ai_engine.py
├── utils/
├── assets/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ShopEase-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file in the project root directory.

Add your Groq API key:

```text
GROQ_API_KEY=your_actual_groq_api_key
```

Never upload your real API key to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## RAG Implementation

ShopEase AI uses a BM25-based retrieval system.

The retrieval process:

1. Loads information from the knowledge base.
2. Splits the documents into searchable sections.
3. Tokenizes the text.
4. Calculates BM25 relevance scores for the customer's query.
5. Retrieves the most relevant sections.
6. Sends the retrieved context to Groq AI.
7. Generates a conversational response.

The BM25 retrieval algorithm is implemented using Python's built-in modules without requiring NumPy.

## Knowledge Base

The knowledge base contains:

- Company information
- Product catalogue
- Shipping policy
- Payment support information
- Return and refund policy
- Frequently Asked Questions (FAQs)

## Testing

The chatbot was tested with:

- Product price questions
- Return policy questions
- Unknown product questions

It successfully retrieved relevant information and avoided inventing unavailable product prices.

## Deployment

Live Application: https://shopease-ai-uxe5ujch2rnlxss38rcff6.streamlit.app/

## GitHub Repository

Repository URL: To be added after publishing.

## Screenshots

Screenshots will be added here.

## Future Improvements

- Real order tracking integration
- Customer authentication
- Semantic search using embeddings
- Multilingual customer support
- Improved analytics and conversation history

## Disclaimer

ShopEase is a fictional e-commerce company created for an academic project. The chatbot does not access real customer orders or payment systems.

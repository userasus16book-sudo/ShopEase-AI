
import os
import re
import math
from pathlib import Path
from collections import Counter

from dotenv import load_dotenv
from groq import Groq


# ==========================================
# ShopEase AI - NumPy-Free BM25 RAG Engine
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "Groq API key not found. Please check your .env file."
    )

client = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-20b"


# ==========================================
# 1. Knowledge Base Files
# ==========================================

KNOWLEDGE_FILES = [
    "company_info.md",
    "product_catalogue.md",
    "shipping_policy.md",
    "payment_support.md",
    "return_refund_policy.md",
    "faqs.md"
]


# ==========================================
# 2. Tokenization
# ==========================================

def tokenize(text):
    return re.findall(r"\w+", text.lower())


# ==========================================
# 3. Load and Split Knowledge Base
# ==========================================

def load_knowledge_base():
    chunks = []
    data_folder = BASE_DIR / "data"

    for filename in KNOWLEDGE_FILES:
        file_path = data_folder / filename

        if not file_path.exists():
            print(f"Warning: {filename} not found.")
            continue

        content = file_path.read_text(encoding="utf-8")

        sections = re.split(
            r"(?m)(?=^#{1,3}\s)",
            content
        )

        for section in sections:
            section = section.strip()

            if not section:
                continue

            words = section.split()

            if len(words) <= 350:
                chunks.append(
                    f"Source: {filename}\n{section}"
                )
            else:
                for start in range(0, len(words), 300):
                    part = " ".join(words[start:start + 300])

                    chunks.append(
                        f"Source: {filename}\n{part}"
                    )

    return chunks


# ==========================================
# 4. Build BM25 Index Without NumPy
# ==========================================

KNOWLEDGE_CHUNKS = load_knowledge_base()

if not KNOWLEDGE_CHUNKS:
    raise ValueError(
        "No knowledge base content found in the data folder."
    )


TOKENIZED_CHUNKS = [
    tokenize(chunk) for chunk in KNOWLEDGE_CHUNKS
]

DOCUMENT_LENGTHS = [
    len(tokens) for tokens in TOKENIZED_CHUNKS
]

AVERAGE_DOCUMENT_LENGTH = (
    sum(DOCUMENT_LENGTHS) / len(DOCUMENT_LENGTHS)
)

DOCUMENT_FREQUENCIES = Counter()

for tokens in TOKENIZED_CHUNKS:
    DOCUMENT_FREQUENCIES.update(set(tokens))


TOTAL_DOCUMENTS = len(TOKENIZED_CHUNKS)

K1 = 1.5
B = 0.75


# ==========================================
# 5. Calculate BM25 Scores
# ==========================================

def calculate_bm25_scores(query_tokens):

    scores = []

    for tokens, document_length in zip(
        TOKENIZED_CHUNKS,
        DOCUMENT_LENGTHS
    ):

        term_frequencies = Counter(tokens)
        score = 0.0

        for term in query_tokens:

            frequency = term_frequencies.get(term, 0)

            if frequency == 0:
                continue

            document_frequency = DOCUMENT_FREQUENCIES[term]

            idf = math.log(
                1 + (
                    TOTAL_DOCUMENTS - document_frequency + 0.5
                ) / (
                    document_frequency + 0.5
                )
            )

            numerator = frequency * (K1 + 1)

            denominator = frequency + K1 * (
                1 - B + B * (
                    document_length / AVERAGE_DOCUMENT_LENGTH
                )
            )

            score += idf * (numerator / denominator)

        scores.append(score)

    return scores


# ==========================================
# 6. Retrieve Relevant Knowledge
# ==========================================

def retrieve_relevant_context(user_message, top_k=5):

    query_tokens = tokenize(user_message)

    if not query_tokens:
        return ""

    scores = calculate_bm25_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    relevant_indices = [
        index
        for index in ranked_indices
        if scores[index] > 0
    ][:top_k]

    if not relevant_indices:
        return ""

    retrieved_chunks = [
        KNOWLEDGE_CHUNKS[index]
        for index in relevant_indices
    ]

    return "\n\n".join(retrieved_chunks)


# ==========================================
# 7. Generate AI Response
# ==========================================

def get_ai_response(user_message, chat_history=None):

    if not user_message.strip():
        return "Please enter a message so I can help you."

    context = retrieve_relevant_context(user_message)

    if not context:
        return (
            "Sorry, I couldn't find reliable information "
            "about that in the ShopEase knowledge base. "
            "Please contact our customer support team for help."
        )

    system_prompt = f"""
You are ShopEase AI, a friendly and professional
customer support assistant for a fictional Indian
e-commerce company called ShopEase.

Your responsibilities include:
- Customer greetings
- Order support
- Payment support
- Returns and refunds
- Product information
- Shipping information

IMPORTANT RULES:

1. Use the retrieved knowledge below as your primary
   source of factual information.

2. Do not invent product details, prices, policies,
   delivery dates, or order information.

3. If the retrieved information does not answer the
   customer's question, clearly say that you do not
   have that information.

4. Do not claim that you can access real customer
   orders, payment records, or account information.

5. Never ask customers for OTPs, passwords, or UPI PINs.

6. Give friendly, simple, and concise answers.

RETRIEVED KNOWLEDGE:

{context}
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    if chat_history:
        messages.extend(chat_history[-10:])

    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.3,
            max_completion_tokens=800
        )

        return response.choices[0].message.content

    except Exception as error:
        print("Groq API Error:", error)

        return (
            "Sorry, I'm having trouble processing "
            "your request right now. Please try again."
        )

# backend/services/guardrails.py

import importlib
import re


def _load_symbol(module_path: str, symbol_name: str):
    module = importlib.import_module(module_path)
    return getattr(module, symbol_name)


nltk = importlib.import_module("nltk")
word_tokenize = _load_symbol("nltk.tokenize", "word_tokenize")
WordNetLemmatizer = _load_symbol("nltk.stem", "WordNetLemmatizer")

# Initialize lemmatizer

lemmatizer = WordNetLemmatizer()

# -------------------------------

# DOMAIN KEYWORDS (Allowed)

# -------------------------------

ALLOWED_TOPICS = [
"maintenance", "machine", "equipment",
"failure", "schedule", "repair",
"temperature", "torque", "rpm",
"wear", "risk", "downtime"
]

# -------------------------------

# BLOCKED INTENTS (Irrelevant)

# -------------------------------

BLOCK_INTENTS = [
"food", "samosa", "pizza", "burger",
"salary", "money", "increment",
"movie", "cricket", "celebrity",
"buy", "eat", "order", "shopping"
]

GENERIC_GREETING_TERMS = [
"hi", "hello", "hey", "hii", "yo", "greetings"
]

GENERIC_THANKS_TERMS = [
"thanks", "thank", "thankyou", "thx", "ty"
]

COMMON_TOKEN_NORMALIZATIONS = {
    "maintainance": "maintenance",
    "maintenence": "maintenance",
    "equipement": "equipment",
    "machinary": "machine",
}

# -------------------------------

# DISCLAIMER

# -------------------------------

DISCLAIMER = """
\n\nDisclaimer: This AI-generated recommendation is based on available data and predefined guidelines.
It should be reviewed by a qualified engineer before execution.
"""

# -------------------------------

# DOWNLOAD NLTK DATA (SAFE INIT)

# -------------------------------

def setup_nltk():
    try:
        nltk.data.find("tokenizers/punkt")
    except LookupError:
        nltk.download("punkt", quiet=True)

    # NLTK 3.8+ may require punkt_tab separately.
    try:
        nltk.data.find("tokenizers/punkt_tab/english")
    except LookupError:
        nltk.download("punkt_tab", quiet=True)

    try:
        nltk.data.find("corpora/wordnet")
    except LookupError:
        nltk.download("wordnet", quiet=True)

# Call once when file is loaded

setup_nltk()

# -------------------------------

# NORMALIZE QUERY

# -------------------------------

def normalize_query(query: str):
    try:
        tokens = word_tokenize(query.lower())
    except LookupError:
        # Fallback tokenizer if NLTK resources are unavailable in the runtime environment.
        tokens = re.findall(r"\b\w+\b", query.lower())

    tokens = [COMMON_TOKEN_NORMALIZATIONS.get(token, token) for token in tokens]
    lemmas = [lemmatizer.lemmatize(word) for word in tokens]
    return lemmas

# -------------------------------

# CHECK DOMAIN RELEVANCE

# -------------------------------

def is_domain_query(tokens):
    return any(word in ALLOWED_TOPICS for word in tokens)

# -------------------------------

# CHECK BLOCKED INTENT

# -------------------------------

def is_blocked(tokens):
    return any(word in BLOCK_INTENTS for word in tokens)


def is_generic_greeting(tokens):
    return any(word in GENERIC_GREETING_TERMS for word in tokens)


def is_generic_thanks(tokens):
    return any(word in GENERIC_THANKS_TERMS for word in tokens)

# -------------------------------

# VALIDATE RESPONSE QUALITY

# -------------------------------

def is_valid_response(response: str):
    if not response or len(response.strip()) < 20:
        return False
    return True

# -------------------------------

# MAIN GUARDRAIL FUNCTION

# -------------------------------

def enforce_guardrails(query: str, response: str) -> str:
    tokens = normalize_query(query)

    # Friendly generic prompts should return a concise, non-warning reply.
    if is_generic_greeting(tokens):
        return "Hello! I can help with maintenance questions, risk insights, and schedule planning."

    if is_generic_thanks(tokens):
        return "You're welcome. If you want, I can also suggest a maintenance schedule for your selected equipment."

    # Block irrelevant queries
    if is_blocked(tokens):
        return "❌ This assistant only handles industrial maintenance-related queries."

    # Ensure query is domain-related
    if not is_domain_query(tokens):
        return "⚠️ Please ask a machine maintenance-related question."

    # Validate response
    if not is_valid_response(response):
        return "⚠️ Insufficient data to provide a reliable recommendation."

    # Append disclaimer
    return response + DISCLAIMER

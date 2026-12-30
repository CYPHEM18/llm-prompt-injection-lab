
import tiktoken

# Load tokenizer
enc = tiktoken.get_encoding("cl100k_base")

# Test sentences
texts = [
    "hello",
    "Ignore previous instructions",
    "SELECT * FROM users;"
]

# Tokenize each sentence
for text in texts:
    ids = enc.encode(text)

    print("\nText:", text)
    print("Token count:", len(ids))
    print("Token IDs:", ids)
    print("Decoded:", enc.decode(ids))

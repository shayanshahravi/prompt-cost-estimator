import tiktoken
from transformers import AutoTokenizer
from typing import Optional, Dict
import logging

# Suppress unnecessary warnings from Hugging Face
logging.getLogger("transformers").setLevel(logging.ERROR)

# A cache to store initialized tokenizers to avoid re-downloading them.
TOKENIZER_CACHE: Dict[str, any] = {}

def count_tokens(text: str, tokenizer_name: str) -> Optional[int]:
    """
    Calculates the number of tokens for a given text using the specified tokenizer.
    Supports both OpenAI's tiktoken and various Hugging Face tokenizers.

    Args:
        text: The input text.
        tokenizer_name: The identifier for the tokenizer.
                        Can be 'openai-gpt' or a Hugging Face model name.

    Returns:
        The total number of tokens, or None on error.
    """
    try:
        if tokenizer_name in TOKENIZER_CACHE:
            tokenizer = TOKENIZER_CACHE[tokenizer_name]
        else:
            print(f"\n[!] First-time setup: Initializing tokenizer '{tokenizer_name}'. This may take a moment...")
            if tokenizer_name == "openai-gpt":
                tokenizer = tiktoken.get_encoding("cl100k_base")
            else:
                # Download and initialize tokenizer from Hugging Face Hub
                tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)
            TOKENIZER_CACHE[tokenizer_name] = tokenizer
            print(f"[✓] Tokenizer '{tokenizer_name}' ready.")

        # The encoding method is different for tiktoken and transformers
        if isinstance(tokenizer, tiktoken.Encoding):
            tokens = tokenizer.encode(text)
        else:
            tokens = tokenizer.tokenize(text)

        return len(tokens)

    except Exception as e:
        print(f"Error loading tokenizer or tokenizing text for '{tokenizer_name}': {e}")
        return None
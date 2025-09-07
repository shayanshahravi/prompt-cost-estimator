import json
from typing import Dict, Optional

def load_pricing_data(file_path: str) -> Optional[Dict]:
    """
    Loads model pricing data from a JSON file.

    Args:
        file_path: The path to the model_prices.json file.

    Returns:
        A dictionary containing the pricing data, or None if the file
        cannot be found or parsed.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Pricing file not found at '{file_path}'.")
        return None
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from '{file_path}'. Check for syntax errors.")
        return None
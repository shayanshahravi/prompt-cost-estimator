from typing import Dict, Any, Optional

def calculate_cost(
    input_token_count: int,
    prices: Dict[str, Any],
    output_token_count: Optional[int] = 0
) -> Dict[str, float]:
    """
    Calculates the estimated cost for a given number of tokens based on model pricing.

    Args:
        input_token_count: The number of input tokens.
        prices: A dictionary containing the model's pricing information.
        output_token_count: The estimated number of output tokens.

    Returns:
        A dictionary containing the calculated input and output costs.
    """
    input_cost_per_million = prices.get("input_cost_per_million", 0.0)
    output_cost_per_million = prices.get("output_cost_per_million", 0.0)

    # Calculate cost based on price per 1 million tokens
    input_cost = (input_token_count / 1_000_000) * input_cost_per_million
    output_cost = (output_token_count / 1_000_000) * output_cost_per_million

    return {
        "input_cost": input_cost,
        "output_cost": output_cost
    }
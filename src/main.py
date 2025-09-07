import argparse
import sys
from typing import Optional, List, Dict, Any

# --- Imports have been simplified to match the new flat structure ---
from .tokenizer import count_tokens
from .calculator import calculate_cost
from .config_loader import load_pricing_data
from .reporter import save_report

PRICING_FILE = 'model_prices.json'

def get_text_from_input(args) -> Optional[str]:
    """
    Gets text from file, stdin, or direct text argument.
    """
    if args.text:
        return args.text
    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"Error: File not found at '{args.file}'")
            return None
    if not sys.stdin.isatty():
        stdin_text = sys.stdin.read()
        if stdin_text:
            return stdin_text
    return None

def main():
    """
    The main entry point for the professional Prompt Cost Estimator CLI.
    """
    parser = argparse.ArgumentParser(
        description="Calculate token count and API cost for a text prompt across multiple LLMs.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument(
        '-t', '--text',
        type=str,
        help='A string of text to analyze directly.'
    )
    input_group.add_argument(
        '-f', '--file',
        type=str,
        help='Path to a text file to analyze.'
    )
    parser.add_argument(
        '-o', '--output-tokens',
        type=int,
        default=0,
        help='Estimated number of tokens for the model\'s output. Defaults to 0.'
    )
    parser.add_argument(
        '--save',
        type=str,
        metavar='FILENAME',
        help='Save the report to a specified file (e.g., report.csv or report.json).'
    )
    args = parser.parse_args()

    text_to_analyze = get_text_from_input(args)
    if not text_to_analyze:
        parser.print_help()
        print("\nError: No input text provided. Please use -t, -f, or pipe data to the script.")
        return

    pricing_data = load_pricing_data(PRICING_FILE)
    if not pricing_data:
        return

    # --- Print analysis to console ---
    print("\n--- Prompt Cost Analysis ---")
    print(f"Input Text Length: {len(text_to_analyze)} characters")
    if args.output_tokens > 0:
        print(f"Estimated Output Tokens: {args.output_tokens} tokens")
    print(f"\n{'Model':<30} | {'Input Tokens':<12} | {'Input Cost (USD)':<20} | {'Output Cost (USD)'}")
    print("-" * 95)

    results: List[Dict[str, Any]] = []

    for model_name, details in pricing_data.items():
        tokenizer_name = details.get("tokenizer")
        if not tokenizer_name:
            print(f"Warning: No tokenizer specified for {model_name}. Skipping.")
            continue

        token_count = count_tokens(text_to_analyze, tokenizer_name)
        
        row_data = {"Model": model_name}

        if token_count is not None:
            cost_info = calculate_cost(token_count, details, args.output_tokens)
            input_cost = cost_info['input_cost']
            output_cost = cost_info['output_cost']
            
            row_data.update({
                "Input Tokens": token_count,
                "Input Cost (USD)": f"${input_cost:,.6f}",
                "Est. Output Tokens": args.output_tokens,
                "Output Cost (USD)": f"${output_cost:,.6f}"
            })

            print(f"{model_name:<30} | {token_count:<12} | ${input_cost:,.6f}{' ':<10} | ${output_cost:,.6f}")
        else:
            row_data.update({
                "Input Tokens": "Error",
                "Input Cost (USD)": "N/A",
                "Est. Output Tokens": args.output_tokens,
                "Output Cost (USD)": "N/A"
            })
            print(f"{model_name:<30} | {'Error':<12} | {'N/A':<20} | {'N/A'}")
        
        results.append(row_data)

    print("-" * 95)
    
    # --- Save report to file if requested ---
    if args.save:
        save_report(results, args.save)

if __name__ == "__main__":
    main()
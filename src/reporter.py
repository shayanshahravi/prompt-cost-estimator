import csv
import json
from typing import List, Dict, Any

def save_report(data: List[Dict[str, Any]], filename: str):
    """
    Saves the analysis report to a file, detecting the format from the extension.

    Args:
        data: A list of dictionaries, where each dictionary is a row of data.
        filename: The output filename (e.g., 'report.csv' or 'report.json').
    """
    if filename.lower().endswith('.csv'):
        _save_csv(data, filename)
    elif filename.lower().endswith('.json'):
        _save_json(data, filename)
    else:
        print(f"Error: Unsupported file format for '{filename}'. Please use .csv or .json.")

def _save_csv(data: List[Dict[str, Any]], filename: str):
    """Saves data to a CSV file."""
    if not data:
        print("Warning: No data to save to CSV.")
        return
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f"\n[✓] Report successfully saved to {filename}")
    except IOError as e:
        print(f"Error writing to CSV file: {e}")

def _save_json(data: List[Dict[str, Any]], filename: str):
    """Saves data to a JSON file."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        print(f"\n[✓] Report successfully saved to {filename}")
    except IOError as e:
        print(f"Error writing to JSON file: {e}")
"""
exporter.py
Handles exporting flashcards to JSON and CSV formats.
"""

import json
import csv
import os
from datetime import datetime


def export_to_json(flashcards: list[dict], output_path: str = None) -> str:
    """
    Export flashcards to a JSON file.

    Args:
        flashcards: List of flashcard dicts.
        output_path: Optional output file path. Auto-generated if not provided.

    Returns:
        The path to the saved file.
    """
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"flashcards_{timestamp}.json"

    data = {
        "generated_at": datetime.now().isoformat(),
        "total_cards": len(flashcards),
        "flashcards": flashcards,
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return output_path


def export_to_csv(flashcards: list[dict], output_path: str = None) -> str:
    """
    Export flashcards to a CSV file (compatible with Anki and other tools).

    Args:
        flashcards: List of flashcard dicts.
        output_path: Optional output file path. Auto-generated if not provided.

    Returns:
        The path to the saved file.
    """
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"flashcards_{timestamp}.csv"

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["question", "answer"])
        writer.writeheader()
        writer.writerows(flashcards)

    return output_path


def print_flashcards(flashcards: list[dict]) -> None:
    """
    Pretty-print flashcards to the terminal.

    Args:
        flashcards: List of flashcard dicts.
    """
    print("\n" + "=" * 60)
    print(f"  📚 GENERATED FLASHCARDS ({len(flashcards)} cards)")
    print("=" * 60)

    for i, card in enumerate(flashcards, 1):
        print(f"\n  Card {i}/{len(flashcards)}")
        print(f"  {'─' * 50}")
        print(f"  ❓ Q: {card['question']}")
        print(f"  ✅ A: {card['answer']}")

    print("\n" + "=" * 60)

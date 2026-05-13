"""
main.py
CLI entry point for the Studyflash PDF-to-Flashcard Generator.

Usage:
    python main.py <pdf_path> [options]

Examples:
    python main.py lecture_notes.pdf
    python main.py lecture_notes.pdf --cards 15
    python main.py lecture_notes.pdf --format csv
    python main.py lecture_notes.pdf --cards 20 --format json --output my_cards.json
"""

import argparse
import sys
import os

from pdf_parser import extract_text_from_pdf, chunk_text
from flashcard_generator import generate_flashcards, generate_flashcards_from_chunks
from exporter import export_to_json, export_to_csv, print_flashcards


def parse_args():
    parser = argparse.ArgumentParser(
        description="📚 Studyflash — Generate flashcards from a PDF using AI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py notes.pdf
  python main.py notes.pdf --cards 15
  python main.py notes.pdf --format csv
  python main.py notes.pdf --cards 20 --format json --output my_cards.json
        """,
    )

    parser.add_argument(
        "pdf",
        help="Path to the PDF file to convert into flashcards",
    )
    parser.add_argument(
        "--cards",
        type=int,
        default=10,
        help="Number of flashcards to generate (default: 10)",
    )
    parser.add_argument(
        "--format",
        choices=["json", "csv", "both"],
        default=None,
        help="Export format: json, csv, or both (default: print to terminal only)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output file path (optional, auto-generated if not set)",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    # ── Validate PDF path ────────────────────────────────────────────
    if not os.path.exists(args.pdf):
        print(f"❌ Error: File not found — '{args.pdf}'")
        sys.exit(1)

    if not args.pdf.lower().endswith(".pdf"):
        print("❌ Error: The file must be a PDF (.pdf extension).")
        sys.exit(1)

    print(f"\n📄 Studyflash Flashcard Generator")
    print(f"   File   : {args.pdf}")
    print(f"   Cards  : {args.cards}")
    print(f"   Format : {args.format or 'terminal only'}")
    print()

    # ── Step 1: Extract text from PDF ───────────────────────────────
    print("🔍 Extracting text from PDF...")
    try:
        text = extract_text_from_pdf(args.pdf)
        print(f"   ✅ Extracted {len(text):,} characters from PDF.")
    except (FileNotFoundError, ValueError) as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

    # ── Step 2: Chunk text if needed ────────────────────────────────
    chunks = chunk_text(text, max_chars=6000)
    print(f"   📦 Split into {len(chunks)} section(s) for processing.")

    # ── Step 3: Generate flashcards ─────────────────────────────────
    print("\n🤖 Generating flashcards with Claude AI...")
    try:
        if len(chunks) == 1:
            flashcards = generate_flashcards(chunks[0], num_cards=args.cards)
        else:
            cards_per_chunk = max(1, args.cards // len(chunks))
            flashcards = generate_flashcards_from_chunks(chunks, cards_per_chunk)
            # Trim to requested number
            flashcards = flashcards[: args.cards]

        print(f"   ✅ Generated {len(flashcards)} flashcards.")
    except Exception as e:
        print(f"❌ Error generating flashcards: {e}")
        sys.exit(1)

    # ── Step 4: Print to terminal ────────────────────────────────────
    print_flashcards(flashcards)

    # ── Step 5: Export if requested ─────────────────────────────────
    if args.format in ("json", "both"):
        path = export_to_json(flashcards, args.output)
        print(f"\n💾 Saved JSON  → {path}")

    if args.format in ("csv", "both"):
        csv_path = args.output
        if csv_path and not csv_path.endswith(".csv"):
            csv_path = csv_path.replace(".json", ".csv")
        path = export_to_csv(flashcards, csv_path)
        print(f"💾 Saved CSV   → {path}")

    print("\n✨ Done! Happy studying.\n")


if __name__ == "__main__":
    main()

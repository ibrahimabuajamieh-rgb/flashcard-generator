"""
flashcard_generator.py
Generates Q&A flashcards from text using the Anthropic Claude API.
"""

import json
import anthropic


def generate_flashcards(text: str, num_cards: int = 10) -> list[dict]:
    """
    Generate flashcards from a block of text using Claude.

    Args:
        text: The study material text.
        num_cards: Number of flashcards to generate.

    Returns:
        List of dicts with 'question' and 'answer' keys.
    """
    client = anthropic.Anthropic()

    prompt = f"""You are an expert study assistant. Your job is to create high-quality flashcards from the following study material.

Generate exactly {num_cards} flashcards as a JSON array. Each flashcard must have:
- "question": a clear, specific question that tests understanding
- "answer": a concise but complete answer

Rules:
- Focus on key concepts, definitions, and important facts
- Questions should be specific, not vague
- Answers should be concise (1-3 sentences)
- Vary the question types (what, why, how, define, compare)
- Return ONLY valid JSON, no extra text

Study material:
\"\"\"
{text}
\"\"\"

Return format:
[
  {{"question": "...", "answer": "..."}},
  ...
]"""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )

    response_text = message.content[0].text.strip()

    # Strip markdown code fences if present
    if response_text.startswith("```"):
        lines = response_text.split("\n")
        response_text = "\n".join(lines[1:-1])

    flashcards = json.loads(response_text)

    if not isinstance(flashcards, list):
        raise ValueError("Unexpected response format from Claude API.")

    return flashcards


def generate_flashcards_from_chunks(
    chunks: list[str], cards_per_chunk: int = 5
) -> list[dict]:
    """
    Generate flashcards across multiple text chunks.

    Args:
        chunks: List of text chunks from the PDF.
        cards_per_chunk: Number of cards to generate per chunk.

    Returns:
        Combined list of flashcards from all chunks.
    """
    all_flashcards = []

    for i, chunk in enumerate(chunks):
        print(f"  Generating flashcards for section {i + 1}/{len(chunks)}...")
        cards = generate_flashcards(chunk, num_cards=cards_per_chunk)
        all_flashcards.extend(cards)

    return all_flashcards

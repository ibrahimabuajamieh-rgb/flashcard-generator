# 📚 Studyflash Flashcard Generator

A Python CLI tool that automatically generates AI-powered flashcards from PDF study materials — built as part of my internship at **[Studyflash](https://studyflash.ai)**.

Upload a PDF (lecture notes, slides, summaries) and get smart Q&A flashcards in seconds, powered by the **Claude AI API**.

---

## ✨ Features

- 📄 **PDF text extraction** — works with lecture notes, slides, and study guides
- 🤖 **AI-generated flashcards** — uses Claude to create meaningful Q&A pairs
- 📦 **Smart chunking** — handles large PDFs by splitting them into sections
- 💾 **Flexible export** — print to terminal, save as JSON or CSV (Anki-compatible)
- ⚙️ **Simple CLI** — easy to use, easy to extend

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/studyflash-flashcard-generator.git
cd studyflash-flashcard-generator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your Anthropic API key

```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

> Get your free API key at [console.anthropic.com](https://console.anthropic.com)

### 4. Run it

```bash
python main.py your_notes.pdf
```

---

## 📖 Usage

```
python main.py <pdf_path> [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `pdf` | Path to the PDF file | required |
| `--cards N` | Number of flashcards to generate | 10 |
| `--format` | Export format: `json`, `csv`, or `both` | terminal only |
| `--output` | Output file path | auto-generated |

### Examples

```bash
# Generate 10 flashcards, print to terminal
python main.py lecture_notes.pdf

# Generate 20 flashcards
python main.py lecture_notes.pdf --cards 20

# Export as CSV (Anki-compatible)
python main.py lecture_notes.pdf --format csv

# Export as both JSON and CSV
python main.py lecture_notes.pdf --cards 15 --format both

# Specify output filename
python main.py lecture_notes.pdf --format json --output my_flashcards.json
```

---

## 📂 Project Structure

```
studyflash-flashcard-generator/
├── main.py                 # CLI entry point
├── pdf_parser.py           # PDF text extraction & chunking
├── flashcard_generator.py  # Claude API integration
├── exporter.py             # JSON / CSV export + terminal display
├── requirements.txt        # Python dependencies
└── README.md
```

---

## 📤 Output Formats

### Terminal
```
============================================================
  📚 GENERATED FLASHCARDS (10 cards)
============================================================

  Card 1/10
  ──────────────────────────────────────────────────
  ❓ Q: What is spaced repetition?
  ✅ A: A learning technique that schedules reviews at increasing intervals to improve long-term retention.
```

### JSON
```json
{
  "generated_at": "2024-01-15T10:30:00",
  "total_cards": 10,
  "flashcards": [
    {
      "question": "What is spaced repetition?",
      "answer": "A learning technique that schedules reviews at increasing intervals."
    }
  ]
}
```

### CSV (Anki-compatible)
```
question,answer
What is spaced repetition?,"A learning technique that schedules reviews at increasing intervals."
```

---

## 🛠️ Built With

- [Anthropic Claude API](https://anthropic.com) — AI flashcard generation
- [pdfplumber](https://github.com/jsvine/pdfplumber) — PDF text extraction
- Python 3.10+

---

## 📝 License

MIT License — feel free to use, modify, and share.

---

> Built with ❤️ during my Software Engineering Internship at [Studyflash](https://studyflash.ai)

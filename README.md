# local-rag-lite

A lightweight, fully local retrieval tool. It loads your PDF, TXT and Markdown documents, splits them into overlapping chunks, and returns the most relevant passages for any question you type in the terminal. No external APIs or vector databases are required.

## Features

- Reads `.pdf`, `.txt` and `.md` files from a local `data/` folder
- Splits documents into 100-word chunks with a 20-word overlap
- Ranks chunks with TF-IDF and cosine similarity
- Interactive command-line interface that shows source file, relevance score and passage text

## Tech Stack

- Python 3
- [pypdf](https://pypi.org/project/pypdf/) for PDF text extraction
- [scikit-learn](https://scikit-learn.org/) for TF-IDF vectorization and cosine similarity

## Project Structure

```
local-rag-lite/
├── data/
│   └── sample_notes.txt   # Sample document for testing
├── loader.py              # Document loading and chunking
├── search.py              # TF-IDF search (DocumentSearcher)
├── main.py                # Command-line interface
├── requirements.txt       # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## Installation

```bash
git clone https://github.com/Merttuncel1/local-rag-lite.git
cd local-rag-lite
python -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Place your `.pdf`, `.txt` or `.md` files in the `data/` folder.
2. Run the CLI:

```bash
python main.py
```

3. Type a question and press Enter. Type `exit` to quit.

Example:

```
> What is natural language processing?
[1] Source: sample_notes.txt | Score: 0.4123
Natural Language Processing (NLP) focuses on enabling computers to understand...
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

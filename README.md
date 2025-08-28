# Smart Librarian GPT

A Python project that recommends books and provides summaries using OpenAI GPT and RAG.

## Prerequisites

- Python 3.8+
- pip

## Setup

1. **Clone the repository**  
   Run in terminal:  
   `git clone <repo-url>`

2. **Install dependencies**  
   Run in terminal:  
   `pip install -r requirements.txt`

3. **Set up environment variables**  
   Create a `.env` file in the root directory with your OpenAI API key:  
   `OPENAI_API_KEY=your_openai_api_key`

4. **Prepare the vector database**  
   Run in terminal:  
   `python load_books.py`  
   This will populate the Chroma vector store with book summaries.

## Run

1. Start the main application:  
   `python main.py`

## Usage

- Interact with the librarian in the terminal.
- Type `exit` to quit.

## Project Structure

- `main.py` — Main CLI app
- `load_books.py` — Populates vector DB
- `db/book_summaries.json` — Book summaries
- `services/` — RAG, tools, filters, summary logic
  - `rag.py` — Retrieves book recommendations using RAG and vector search
  - `tools.py` — Defines AI tool functions for recommendations and summaries
  - `filters.py` — Filters offensive language from user input

## Testing

To test if your API key is loaded correctly, run:  
`python testCheie.py`
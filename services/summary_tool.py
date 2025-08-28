import json

def get_summary_by_title(title: str) -> str:
    with open("db/book_summaries.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get(title, "Rezumat indisponibil pentru acest titlu.")
import json
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI
from langchain_core.documents import Document

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small", client=client.embeddings)

with open("db/book_summaries.json", "r", encoding="utf-8") as f:
    book_data = json.load(f)

docs = [
    Document(page_content=summary, metadata={"title": title})
    for title, summary in book_data.items()
]

db = Chroma.from_documents(docs, embedding=embeddings, persist_directory="db/chroma_store")
db.persist()

print("Vector populat cu succes.")

import os
import json
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_chroma import Chroma
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def get_book_recommendation_from_rag(query: str) -> str:
    with open("db/book_summaries.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small", client=client.embeddings)
    docs = [Document(page_content=summary, metadata={"title": title}) for title, summary in data.items()]
    db = Chroma.from_documents(docs, embedding=embeddings, persist_directory="db/chroma_store")
    retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 1})

    results = retriever.invoke(query)
    if results:
        return results[0].metadata["title"]
    return "Nu am gasit o recomandare potrivita."


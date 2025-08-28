from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("OPENAI_API_KEY")

if key:
    print("Cheia a fost citita corect:", key[:10] + "...")
else:
    print("Cheia NU a fost gasita.")

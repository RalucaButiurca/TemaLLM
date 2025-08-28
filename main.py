import os
import json
import textwrap
from dotenv import load_dotenv
from openai import OpenAI
from services.rag import get_book_recommendation_from_rag
from services.tools import tools
from services.summary_tool import get_summary_by_title
from services.filters import is_clean_input


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)


print("Smart Librarian GPT\n")
print("Scrie 'exit' pentru a iesi.\n")

while True:
    user_input = input("Tu: ")

    if user_input.strip().lower() == "exit":
        print("La revedere!\n")
        break

    if not is_clean_input(user_input):
        print("GPT: Te rog foloseste un limbaj adecvat. Intrebarea nu a fost trimisa catre AI.\n")
        continue

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "user", "content": user_input}
        ],
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

    if message.tool_calls:
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            if tool_name == "get_book_recommendation_from_rag":
                result = get_book_recommendation_from_rag(arguments["query"])
                print(f"Recomandare AI: {result}\n")

                summary = get_summary_by_title(result)
                print(f"Rezumat pentru '{result}':\n")
                print(textwrap.fill(summary, width=150))
                print()

            elif tool_name == "get_summary_by_title":
                result = get_summary_by_title(arguments["title"])
                print(f"Rezumat pentru '{arguments['title']}':\n")
                print(textwrap.fill(result, width=150))
                print()

    else:
        print("GPT: ", message.content, "\n")

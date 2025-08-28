tools = [
    {
        "type": "function",
        "function": {
            "name": "get_book_recommendation_from_rag",
            "description": "Recomanda o carte pe baza unei descrieri sau teme date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Tema sau descriere a preferintei utilizatorului."}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Returneaza un rezumat detaliat pentru un titlu exact de carte.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Titlul complet al cartii."}
                },
                "required": ["title"]
            }
        }
    }
]
blacklist = [
    "idiot",
    "dracu",
    "naibii",
    "tampita",
    "retardata"
]

def is_clean_input(text):
    """
    Verifica daca inputul contine cuvinte ofensatoare.
    Returneaza True daca este curat, False altfel.
    """
    return not any(word.lower() in text.lower() for word in blacklist)

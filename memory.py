# memory.py

MEMORY_FILE = "memory.txt"

def save_memory(user_input):
    with open(MEMORY_FILE, "a") as file:
        file.write(user_input + "\n")

def load_memory():
    try:
        with open(MEMORY_FILE, "r") as file:
            data = file.readlines()
            return "".join(data[-3:])
    except FileNotFoundError:
        return ""
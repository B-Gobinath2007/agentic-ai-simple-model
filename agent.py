# agent.py

from tools import suggest_career
from memory import save_memory, load_memory

def career_agent(user_input):
    previous_data = load_memory()

    save_memory(user_input)

    result = suggest_career(user_input)

    if previous_data:
        return f"Previous Interests: {previous_data}\nCurrent Suggestion: {result}"
    
    return result
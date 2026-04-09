# main.py

from agent import career_agent

print("🤖 AI Career Guidance Agent Started")
print("Type 'exit' to stop\n")

while True:
    user_input = input("Enter your skills/interests: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = career_agent(user_input)
    print("\nSuggested Career Path:")
    print(response)
    print("-" * 50)
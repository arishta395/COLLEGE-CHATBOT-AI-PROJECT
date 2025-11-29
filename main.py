"""main.py
Command-line interface for the college chatbot.
"""

from bot_module import handle_query

def welcome():
    print("\nWelcome to the College Info Chatbot!")
    print("Type your question and press Enter. Type 'exit' or 'quit' to stop.")
    print("This bot provides info about student profiles, timetables, notices, and FAQs.\n")

def main():
    welcome()
    history = []
    while True:
        try:
            user = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print('\nGoodbye!')
            break
        if not user:
            continue
        history.append(('user', user))
        response = handle_query(user)
        if response == 'exit':
            print('Bot: Goodbye! Have a nice day.')
            break
        print("Bot:", response)
        history.append(('bot', response))

    # optional: save conversation history
    save = input("Do you want to save the conversation history? (y/n): ").strip().lower()
    if save == 'y':
        fname = input("Filename to save to (e.g., convo.txt): ").strip() or 'convo.txt'
        try:
            with open(fname, 'w', encoding='utf-8') as f:
                for role, text in history:
                    f.write(f"{role.upper()}: {text}\n")
            print(f"Conversation saved to {fname}")
        except Exception as e:
            print("Failed to save conversation:", e)

if __name__ == '__main__':
    main()

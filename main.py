from assistant import get_response
from calculator import calculate
from notes import save_note, get_notes

def start_assistant():
    print("=" * 50)
    print("       Smart Terminal Assistant")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'exit' to close the assistant.")
    context = {}

    while True:
        user_input = input("\nYou:").strip()
        normalized_input = " ".join(user_input.lower().split())
        
        if normalized_input in ["bye", "exit", "quit", "goodbye"]:
            print("Assistant: Goodbye! Have a great day.")
            break

        elif normalized_input == "calculate":
            try:
                num1 = float(input("Enter the first number: "))
                operator = input("Enter the operator(+,-,*,/): ")
                num2 = float(input("Enter the second number: "))

                result = calculate(num1, operator, num2)
                print(f"Assistant: The Result = {result}")

            except ValueError as error:
                print(f"Assistant: Error - {error}")

        elif user_input.lower() == "save note":
            note = input("Enter your note: ").strip()

            if note:
                print(f"Assistant: {save_note(note)}")
            else:
                print("Assistant: Note cannot be empty.")

        elif user_input.lower() in ["view note", "view notes"]:
            notes = get_notes()

            if notes:
                print("\nAssistant: Your Saved Notes:")

                for index, note in enumerate(notes, start=1):
                    print(f"{index}. {note}")
            else:
                print("Assistant: No saved notes found.")

        else:
            response = get_response(user_input, context)
            print(f"Assistant: {response}")

if __name__ == "__main__":
    start_assistant()
    
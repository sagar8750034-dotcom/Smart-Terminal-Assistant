# Smart Terminal Assistant

A Python-based rule-driven terminal assistant designed to provide basic customer support and perform useful utility operations.

## Features

### Customer Support
- Greeting and basic conversational responses
- Business hours information
- Product and service FAQs
- Payment methods information
- Refund and return assistance
- Order ID collection with basic validation
- Context-aware order tracking conversation
- Helpful fallback responses for unknown queries

### Utility Features
- Current date and time
- Basic calculator (addition, subtraction, multiplication, division)
- Save notes and view saved notes
- Help menu
- Clean exit using `bye`, `exit`, or `quit`

## Technologies Used
- Python
- Regular Expressions (`re`)
- JSON
- `datetime`
- `unittest`

## Project Structure

```text
Smart-Terminal-Assistant/
│
├── main.py
├── assistant.py
├── calculator.py
├── notes.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── tests/
    └── test_assistant.py
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Smart-Terminal-Assistant
```

3. Run the assistant:

```bash
python main.py
```

## Run Tests

Execute the following command:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 16 unit tests covering chatbot responses, contextual order tracking, calculator operations, and note management.

## Example Interaction

```text
You: hi
Assistant: Hello! Welcome to Smart Terminal Assistant.

You: What are your business hours?
Assistant: Our business hours are:
- Monday to Saturday: 9:00 AM to 6:00 PM
- Sunday: Closed

You: Track my order
Assistant:
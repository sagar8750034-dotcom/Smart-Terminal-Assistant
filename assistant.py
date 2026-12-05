import re
from datetime import datetime

def get_response(user_input, context=None):

    """Generate rule based responses based on user input."""

    if context is None:
        context = {}

    message = " ".join(user_input.lower().strip().split())

    if not message:
        if context.get("awaiting_order_id"):
            return "Order ID cannot be empty. Please enter your order ID."
        return "Please Enter Something."

    if message in ["bye", "goodbye", "exit", "quit"]:
        context["awaiting_order_id"] = False
        return "Goodbye! Have a great day."

    if context.get("awaiting_order_id"):
        if not re.fullmatch(r"[a-zA-Z0-9-]{4,20}", user_input.strip()):
            return "Invalid order ID. Please enter a valid order ID."

        order_id = user_input.strip()
        context["awaiting_order_id"] = False
        return (
            f"Thank you for providing your order ID: {order_id}. "
            "This demo assistant does not access live order records."
        )

    if re.search(r"\b(hi|hello|hey)\b", message):
        return "Hello! Welcome to Smart Terminal Assistant."

    elif re.search(r"\b(your name|who are you)\b", message):
        return "I am Smart Terminal Assistant."
    elif re.search(r"\b(how are you|how are things)\b", message):
        return "I am doing well, How Can I Help You?"

    elif re.search(r"\b(business|opening|working|office)\s+hours?\b", 
                   message
                   ):
        return (
            "Our business hours are:\n"
            "- Monday to Saturday: 9:00 AM to 6:00 PM\n"
            "- Sunday: Closed"
        )

    elif re.search(r"\b(products|product|services|what do you offer)\b", message):
        return (
            "We provide general product information and customer support."
        )
    elif re.search(r"\b(payment methods|how can i pay|payment options)\b", message):
        return (
            "We accept cash, credit cards, debit cards, and UPI."
        )
    elif re.search(r"\b(refund|refunds|return|returns)\b", message):
        return (
        "For refund or return assistance, please share your order ID "
        "with our customer support team."
    )
    elif re.search(r"\b(order status|track order|track my order)\b", message):
        context["awaiting_order_id"] = True
        return "Please enter your order ID."
    
    elif "time" in message:
        return f"The Current Time is: {datetime.now().strftime('%I:%M:%S %p')}"

    elif "date" in message:
        return f"The Current Date is: {datetime.now().strftime('%d-%m-%Y')}"

    elif message in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day."

    elif message == "help":
        return (
        "Available commands:\n"
        "- hello / hi\n"
        "- business hours\n"
        "- products / services\n"
        "- payment methods\n"
        "- refund / return\n"
        "- track my order\n"
        "- time\n"
        "- date\n"
        "- your name\n"
        "- help\n"
        "- bye / exit / quit\n"
    )

    else:
        return "I'm sorry, I didn't understand that command yet."

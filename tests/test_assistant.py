import unittest
from assistant import get_response
from calculator import calculate
from notes import save_note, get_notes, NOTES_FILE
from unittest.mock import patch

class TestAssistant(unittest.TestCase):
    
    # Chatbot tests

    def test_greeting(self):
        self.assertIn("Hello", get_response("Hi"))

    def test_empty_input(self):
        self.assertEqual(
            get_response(""),
            "Please Enter Something."
        )

    def test_unknown_command(self):
        self.assertIn(
            "didn't understand",
            get_response("Random command")
        )

    def test_business_hours(self):
        self.assertIn(
            "Monday to Saturday",
            get_response("What are your business hours?")
        )

    def test_payment_faq(self):
        self.assertIn(
            "UPI",
            get_response("How can I pay?")
        )

    def test_refund_faq(self):
        self.assertIn(
            "refund or return",
            get_response("I need a refund")
        )

    def test_valid_order_id(self):
        context = {"awaiting_order_id": True}

        response = get_response("ORD12345", context)

        self.assertIn("ORD12345", response)
        self.assertFalse(context["awaiting_order_id"])

    def test_invalid_order_id(self):
        context = {"awaiting_order_id": True}

        response = get_response("abc", context)

        self.assertIn("Invalid order ID", response)
        self.assertTrue(context["awaiting_order_id"])

    def test_contextual_order_tracking(self):
        context = {}

        first_response = get_response("Track my order", context)
        second_response = get_response("ORD12345", context)

        self.assertIn("enter your order id", first_response.lower())
        self.assertIn("ORD12345", second_response)

    def test_product_faq(self):
        response = get_response("Tell me about your products")
        self.assertIn("product information", response.lower())

    def test_exit_commands(self):
        for command in ["bye", "exit", "quit", "goodbye"]:
            with self.subTest(command=command):
                response = get_response(command)
                self.assertIn("Goodbye", response)

    def test_whitespace_normalization(self):
        response = get_response("  business   hours  ")
        self.assertIn("Monday to Saturday", response)

        # Calculator tests

    def test_addition(self):
        self.assertEqual(calculate(10, "+", 5), 15)

    def test_subtraction(self):
        self.assertEqual(calculate(10, "-", 5), 5)

    def test_multiplication(self):
        self.assertEqual(calculate(8, "*", 8), 64)

    def test_division(self):
        self.assertEqual(calculate(20, "/", 4), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(10, "/", 0)
# Notes tests
    def test_save_note(self):
        test_file = NOTES_FILE.parent / "test_notes.json"

        with patch("notes.NOTES_FILE", test_file):
            self.assertEqual(
                save_note("Learn Python"), "Note saved successfully."
                )
            self.assertEqual(get_notes(), ["Learn Python"])

        test_file.unlink(missing_ok=True)  # Clean up test file

    def test_get_empty_notes(self):
        test_file = NOTES_FILE.parent / "empty_test_notes.json"

        with patch("notes.NOTES_FILE", test_file):
            self.assertEqual(get_notes(), [])

            
if __name__ == "__main__":
    unittest.main()
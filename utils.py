"""Utility functions for string formatting."""

def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word in a string."""
    return " ".join(word.capitalize() for word in text.split())


def is_palindrome(text: str) -> bool:
    """Check if a given string reads the same forwards and backwards."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

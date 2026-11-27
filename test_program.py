#!/usr/bin/env python3
"""Test Python program for Codespaces verification."""

def greet(name: str = "World") -> str:
    return f"Hello, {name} from GitHub Codespaces!"

def calculate(a: int, b: int) -> dict:
    return {
        "sum": a + b,
        "difference": a - b,
        "product": a * b,
        "quotient": a / b if b != 0 else None
    }

if __name__ == "__main__":
    print(greet("Codespace"))
    print(f"Calculation: {calculate(10, 5)}")
    print("Test program completed successfully!")
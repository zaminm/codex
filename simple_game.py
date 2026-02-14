#!/usr/bin/env python3
"""A simple number guessing game."""

from __future__ import annotations

import random


def main() -> None:
    print("🎮 Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 20.")

    target = random.randint(1, 20)
    attempts = 0

    while True:
        guess_text = input("Enter your guess: ").strip()

        if not guess_text.isdigit():
            print("Please enter a whole number.")
            continue

        guess = int(guess_text)
        attempts += 1

        if guess < target:
            print("Too low! Try again.")
        elif guess > target:
            print("Too high! Try again.")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            break


if __name__ == "__main__":
    main()

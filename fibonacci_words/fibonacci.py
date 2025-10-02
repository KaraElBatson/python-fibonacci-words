"""
Fibonacci word generation and utilities
"""

from typing import Dict, List, NamedTuple
import re


class FibonacciWordData(NamedTuple):
    n: int
    word: str
    length: int


def generate_fibonacci_word(n: int) -> FibonacciWordData:
    """
    Generate the nth Fibonacci word.
    F1 = "1", F2 = "0", F(n) = F(n-1) + F(n-2) for n > 2
    """
    if n <= 0:
        raise ValueError("n must be positive")

    if n == 1:
        return FibonacciWordData(n, "1", 1)
    elif n == 2:
        return FibonacciWordData(n, "0", 1)

    fib_words = ["", "1", "0"]

    for i in range(3, n + 1):
        fib_words.append(fib_words[i-1] + fib_words[i-2])

    word = fib_words[n]
    return FibonacciWordData(n, word, len(word))


def get_fibonacci_word_prefix(n: int, k: int) -> str:
    """
    Get the first k symbols of the nth Fibonacci word.
    """
    fib_word = generate_fibonacci_word(n)
    return fib_word.word[:min(k, len(fib_word.word))]


def word_to_binary_array(word: str) -> List[int]:
    """
    Convert a Fibonacci word to an array of numbers (0s and 1s).
    """
    return [int(char) for char in word]


def validate_fibonacci_word(word: str) -> bool:
    """
    Validate that a word follows Fibonacci word constraints (no "00" or "111").
    """
    if "00" in word:
        return False
    if "111" in word:
        return False
    return True


def count_patterns(word: str) -> Dict[str, int]:
    """
    Count occurrences of specific patterns in a word.
    """
    patterns = {}

    # Count single digits
    patterns["0"] = len(re.findall(r'0', word))
    patterns["1"] = len(re.findall(r'1', word))

    # Count pairs
    patterns["00"] = len(re.findall(r'00', word))
    patterns["01"] = len(re.findall(r'01', word))
    patterns["10"] = len(re.findall(r'10', word))
    patterns["11"] = len(re.findall(r'11', word))

    # Count triples
    triple_patterns = ["000", "001", "010", "011", "100", "101", "110", "111"]
    for pattern in triple_patterns:
        patterns[pattern] = len(re.findall(pattern, word))

    return patterns


def golden_ratio_convergence(n_values: List[int]) -> List[float]:
    """
    Calculate the convergence to golden ratio for Fibonacci word lengths.
    """
    ratios = []
    for n in n_values[1:]:  # Start from n=2
        prev_word = generate_fibonacci_word(n-1)
        curr_word = generate_fibonacci_word(n)
        ratio = curr_word.length / prev_word.length if prev_word.length > 0 else 0
        ratios.append(ratio)
    return ratios


def print_fibonacci_words(max_n: int = 10) -> None:
    """
    Print Fibonacci words up to max_n.
    """
    print("Fibonacci Words:")
    print("n\tWord\t\tLength")
    print("-" * 30)

    for n in range(1, max_n + 1):
        fib_word = generate_fibonacci_word(n)
        word_display = fib_word.word if len(fib_word.word) <= 20 else fib_word.word[:17] + "..."
        print(f"{n}\t{word_display.ljust(20)}\t{fib_word.length}")


if __name__ == "__main__":
    # Demo functions
    print_fibonacci_words(8)

    # Test validation
    print("\nValidation tests:")
    for n in range(5, 11):
        fib_word = generate_fibonacci_word(n)
        is_valid = validate_fibonacci_word(fib_word.word)
        print(f"F{n}: {'Valid' if is_valid else 'Invalid'}")

    # Test pattern counting
    print("\nPattern analysis for F10:")
    fib_word = generate_fibonacci_word(10)
    patterns = count_patterns(fib_word.word)
    for pattern, count in sorted(patterns.items()):
        if count > 0:
            print(f"{pattern}: {count}")
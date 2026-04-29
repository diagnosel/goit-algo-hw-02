from collections import deque


def is_palindrome(text: str) -> bool:
    normalized_text = "".join(text.lower().split())
    letters = deque(normalized_text)

    while len(letters) > 1:
        if letters.popleft() != letters.pop():
            return False

    return True


if __name__ == "__main__":
    examples = [
        "Never odd or even",
        "Race car",
        "hello world",
        "А роза упала на лапу Азора",
    ]

    for example in examples:
        result = is_palindrome(example)
        print(f'"{example}" -> {result}')

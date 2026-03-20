import random
from string import ascii_letters, digits, punctuation

def generate_random_number(min_val: int, max_val: int, seed: int | None = None) -> int:
    if seed is not None:
        random.seed(seed)
    return random.randint(min_val, max_val)

def generate_random_text(length: int, digits: bool = False, symbols: bool = False) -> str:
    chars = ascii_letters
    if digits:
        chars += digits
    if symbols:
        chars += punctuation
    return ''.join(random.choice(chars) for _ in range(length))

import re
from typing import Callable

def generator_numbers(text: str):
    pattern = r"\b\d+\.\d+\b"

    for number in re.findall(pattern, text):
        yield float(number)
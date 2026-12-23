"""
Simulate dice throwing
"""

import random
import sys
from collections import Counter


def main() -> list[int]:
    throws = []
    prompt_message = '\nPress Enter to throw the dice / Q to quit...'
    input_typed = input(prompt_message)
    while input_typed.lower() != 'q':
        current_throw = random.randint(1, 6)
        throws.append(current_throw)
        print(f'You rolled a {current_throw}')
        input_typed = input(prompt_message)
    return throws


if __name__ == '__main__':
    result = main()
    count = Counter(result)
    print(count)
    sys.exit(0)

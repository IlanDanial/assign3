import random
import os
import sys


def generate(alphabet, values, len_a, len_b, filepath):
    A = ''.join(random.choice(alphabet) for _ in range(len_a))
    B = ''.join(random.choice(alphabet) for _ in range(len_b))

    with open(filepath, 'w') as f:
        f.write(f"{len(alphabet)}\n")
        for ch, val in zip(alphabet, values):
            f.write(f"{ch} {val}\n")
        f.write(f"{A}\n")
        f.write(f"{B}\n")


def main():
    os.makedirs("data", exist_ok=True)

    alphabet = list("abcdefghij")
    values = [random.randint(1, 10) for _ in alphabet]

    sizes = [25, 50, 75, 100, 150, 200, 300, 400, 500, 750]

    for idx, size in enumerate(sizes, 1):
        filepath = f"data/test_{idx:02d}.in"
        generate(alphabet, values, size, size, filepath)
        print(f"Generated {filepath} with string length {size}")


if __name__ == '__main__':
    main()


#!/usr/bin/env python3

MASK8 = 0xFF
MASK16 = 0xFFFF

ROUND_KEYS = [0xAA, 0xAA, 0xAA, 0xAA]


def round_function(value, key):
    """Nonlinear 8-bit mixing function."""
    x = (value + key) & MASK8
    x ^= (x << 3) & MASK8
    x ^= x >> 5
    x = (x * 0xB5) & MASK8
    x ^= x >> 4
    return x & MASK8


def forward(value):
    """16-bit Feistel permutation."""
    left = (value >> 8) & MASK8
    right = value & MASK8

    for key in ROUND_KEYS:
        left, right = right, left ^ round_function(right, key)

    return ((left << 8) | right) & MASK16


def reverse(value):
    """Reverse Feistel permutation."""
    left = (value >> 8) & MASK8
    right = value & MASK8

    for key in reversed(ROUND_KEYS):
        left, right = right ^ round_function(left, key), left

    return ((left << 8) | right) & MASK16


def main():
    print("INPUT  OUTPUT  REVERSE")
    print("----------------------")

    outputs = set()

    for x in range(0x10000):
        y = forward(x)
        z = reverse(y)

        assert z == x, f"Reverse error: {x:04X}"

        outputs.add(y)

        print(f"{x:04X}   {y:04X}    {z:04X}")

    assert len(outputs) == 65536

    print("\nAll 65536 mappings verified.")
    print("Unique outputs:", len(outputs))


if __name__ == "__main__":
    main()



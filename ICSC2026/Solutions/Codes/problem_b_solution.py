import sys


def checkerboard(n):
    res = []

    for i in range(n):
        items = []
        for j in range(n):
            box = (i + j) % 2
            items.append(box)

        res.append(items)

    return res


def diamond(n):
    res = []
    center = n // 2

    for i in range(n):
        items = []
        for j in range(n):
            if abs(i - center) + abs(j - center) <= center:
                items.append(1)
            else:
                items.append(0)
        res.append(items)

    return res


def generate_shape(n, shape):
    """
    Generates a geometric pattern on an n x n grid.

    Args:
        n: Grid size (n x n, always odd for diamond)
        shape: Either "checkerboard" or "diamond"

    Returns:
        A 2D list of integers (0 or 1) representing the pattern.
    """

    if shape == "diamond":
        return diamond(n)

    if shape == "checkerboard":
        return checkerboard(n)

    # if input does not match any shape
    return []


# --- Main execution block. DO NOT MODIFY ---
if __name__ == "__main__":
    try:
        n = int(input().strip())
        shape = input().strip()

        result = generate_shape(n, shape)
        for row in result:
            print(" ".join(str(x) for x in row))

    except ValueError as e:
        print(f"Input Error: {e}", file=sys.stderr)
        sys.exit(1)
    except EOFError:
        print("Error: Not enough input lines provided.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)

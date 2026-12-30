#!/usr/bin/python3
def get_last_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    result = []
    start = max(0, len(items) - n)
    for i in range(start, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print(get_last_items(data, 3))
    print(get_last_items(data, 5))
    print(get_last_items(data, 10))

def is_even(n):
    if not isinstance(n, int):
        raise TypeError("Argument must be an integer")
    return n % 2 == 0
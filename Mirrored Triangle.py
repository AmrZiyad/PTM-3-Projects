def mirrored_triangle(n):
    for i in range(1, n + 1):
        # Print leading spaces
        print(" " * (n - i), end="")
        # Print asterisks
        print("*" * i)

# Example: 5 rows
rows = 5
mirrored_triangle(rows)

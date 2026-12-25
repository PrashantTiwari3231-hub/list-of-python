"""List comprehensions: transforming and filtering."""

numbers = list(range(1, 21))

squares = [n * n for n in numbers]
print("squares:", squares)

evens = [n for n in numbers if n % 2 == 0]
print("evens:", evens)

# Nested list: a 3x3 grid, flattened with a comprehension
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [cell for row in grid for cell in row]
print("flattened grid:", flat)

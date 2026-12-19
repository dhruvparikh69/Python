def calculate_mul(n):

    total = 10

    for i in range(1, n + 1):
        total = total * i

    return total

print(calculate_mul(10))
numbers = [1, 2, 3, 5, 6]

n = len(numbers) + 1

total = n * (n + 1) // 2

array_sum = 0

for num in numbers:
    array_sum += num

missing = total - array_sum

print("Missing number:", missing)
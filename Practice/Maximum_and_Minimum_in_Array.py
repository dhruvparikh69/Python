numbers =  [25, 10, 45, 5, 30]

max = numbers[0]
min = numbers[0]

for num in numbers:

    if num > max:
        max = num
    if num < min:
        min = num 

print("Maximum:", max)
print("Minimum:", min)
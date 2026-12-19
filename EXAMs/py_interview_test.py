# # SECTION A – STRING CODING

# #  Q1. Write a Python program to reverse a string without using [::-1]

# text = input("Enter a string")

# reverse = ""

# for char in text:
#     reverse = char + reverse

# print("Reversed String:", reverse)

# ####################################################
# # Q2. Write a program to count the number of vowels in a given string.

# text = input("Enter a string:")

# count = 0

# for char in text:
#     if char.lower() in "aeiou":
#         count = count + 1

# print("Vowels:", count)

# ####################################################

# # Q3. Write a program to count how many times a given character occurs in a string.

# text = input("Enter a string:")
# character = input("Enter character:")

# count = 0

# for char in text:
#     if char == character:
#         count = count + 1 

# print(character, "ouccurs", count, "times")

# ####################################################

# # Q4. Write a program to check whether a string is a palindrome.

# text = input("Enter a string")

# reverse = ""

# for char in text:
#     reverse = char + reverse
# if text == reverse:
#     print("Palindrome")

# else: print("Not Palindrome")

# ####################################################

# # Q5. Write a program to count the number of words in a sentence without using split()

# text = input("Enter a string")

# count = 0 
# inside_word = False

# for char in text:
#     if char != "" and inside_word == False:
#         count = count + 1
#         inside_word = True

#     elif char == "":
#         inside_word = False

# print("Number of words:", count)

# ####################################################
# # SECTION B – LIST CODING

# # Q6 Write a program to find the largest number in a list without using max().
# numbers = [12, 45, 7, 89, 23, 56]

# largest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num

# print("Largest:", largest)

# ####################################################

# Q7. Write a program to separate even and odd numbers from a list.

# numbers = [10, 15, 22, 31, 40, 55, 62]

# even_numbers = []
# odd_numbers = []

# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#     else:
#         odd_numbers.append(num)

# print("Even Numbers:", even_numbers)
# print("Odd numbers:", odd_numbers)

# ####################################################




####################################################




####################################################




####################################################




####################################################




####################################################




####################################################




####################################################
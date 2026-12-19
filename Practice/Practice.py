# - Reverse a string
text = "hello"
reversed_text = text[::-1]
print(reversed_text)

# - Palindrome
word = "madam"
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

# - Count characters
txt = "Dhruv"
count = len(txt)
print(count)

# - Character frequency
wrd = "Banana"
freq = {}

for char in wrd:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

print(freq)

# - Remove duplicates
nums = [1, 2, 2,  3, 4, 4, 5] 
unique = []

for num in nums:
    if num not in unique:
        unique.append(num)
print(unique)
# - Find m, aximum
nums = [10, 45, 2, 99, 23]
maximum = nums[0]

for num in nums:
    if num > maximum:
        maximum = num

print(maximum) 

# - Find minimum
nums = [10, 45, 2, 99, 23]
minimum = nums[0]

for num in nums:
    if num < minimum:
        minimum = num

print(minimum)  
# - Second largest
nums = [10, 45, 2, 99, 23, 99]
unique_nums = list(set(nums))  # Remove duplicates
unique_nums.sort()
print(unique_nums[-2])  

# - Rotate list
nums = [1, 2, 3, 4, 5]
k = 2
rotated = nums[-k:] + nums[:-k]
print(rotated) 

# - Merge lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
merged = list1 + list2
print(merged)

# - Frequency counter
items = ["apple", "banana", "apple", "orange", "banana", "apple"]
freq = {}

for item in items:
    freq[item] = freq.get(item, 0) + 1

print(freq) 

# - Common elements
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common = []

for item in list1:
    if item in list2 and item not in common:
        common.append(item)

print(common) 

# - Missing number
nums = [1, 2, 4, 5]
n = 5
expected_sum = n * (n + 1) // 2
actual_sum = sum(nums)
missing = expected_sum - actual_sum
print(missing) 

# - Duplicate number
nums = [1, 3, 4, 2, 2, 5, 3]
seen = set()
duplicates = []

for num in nums:
    if num in seen and num not in duplicates:
        duplicates.append(num)
    seen.add(num)

print(duplicates)

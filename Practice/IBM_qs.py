list1 = [10, 20, 30, 40, 50]

list2 = [30, 40, 50, 60, 70]

common_elements = list(set(list1) & set(list2))
print("Common_elements", common_elements)

text = "swiss"

for char in text:
    if text .count(char) == 1:
        print(char)
        break

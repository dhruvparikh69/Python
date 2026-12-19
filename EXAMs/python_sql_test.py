marks = [78, 65, 92, 45, 88, 56, 73, 81, 69, 95]

# Q1
print("Marks:", marks)


# Q3 display 1st 3 marks 
print("First 3 marks:", marks[0:3])


# Q4 display last 3 makrs 
print("Last 3 marks:", marks[-3:])


# Q5 add new mark to the list 
marks.append(85)
print("List after adding a mark:", marks)


# Q6 remove ne mark from the list 
marks.remove(45)
print("List after removing a mark:", marks)

############################################

# dictionary 


student = {
    "name": "Rahul",
    "age": 17,
    "course": "Science",
    "city": "Pune",
    "marks": 85
}

# Q1 disply dictionary 
print(student)

# Q2 display only name 
print(student["name"])

# Q3 Display only Marks
print(student["marks"])

# Q4 Update city
student["city"] = "Mumbai"

# Q5 add new key grade 
student["grade"] = "A"

print(student)

#################################################

# if-else

marks = int(input("Enter marks: "))

# Q1 Distinct marks
if marks >= 75:
    print("Distinction")

# Q2 first class
elif marks >= 60:
    print("First Class")

# Q3 Second class
elif marks >= 50:
    print("Second Class")

# Q4 Pass
elif marks >= 35:
    print("Pass")

# Q5 Fail
else:
    print("Fail")
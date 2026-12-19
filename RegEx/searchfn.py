import re 

txt = "The rain in Spain"
x = re.search(r"\s", txt)

print("The first white space charachter is located in position:", x.start())

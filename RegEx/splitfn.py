import re

txt = "The rain in Spain"
x = re.split(r"\s", txt)

print(x)

import re 
txt = "The rain in Spain"
x = re.split(r"\s", txt, 2)
print(x)
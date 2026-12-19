# 3. Understand argument ordering
# Python allows positional and keyword arguments together, but positional arguments 
# must come first in a function call.

def calculate(a,b,c):
    print(a,b,c)
calculate(10, 20, c=30)

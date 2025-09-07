
# exercise of mistakes on purpose
"""
n = 17        # legal
17 = n        # SyntaxError: can't assign to literal

x = y = 1     # assigns 1 to both x and y
print(x, y)

n = 5; m = 6  # semicolon separates multiple statements
print(n, m)

n = 5.        # this is a float (5.0)
print(n)

import maath   # spelled wrong

"""

import math

radius = 5
volume = (4/3) * math.pi * radius**3
print("Volume:", volume, "cm^3")


x = 42
s = math.sin(x)
c = math.cos(x)
result = s**2 + c**2
print(result)

# 3 ways to make e^2
a = math.e ** 2
b = math.pow(math.e, 2)
c = math.exp(2)

print(a, b, c)


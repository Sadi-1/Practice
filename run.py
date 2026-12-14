a = 100

print("a:", a)
message = "PYTHON: everything is object!"
print(message)
#  Dunder __builtins__, __init__
type(message)
print(type(message))

'''
    In Python, there are builtin tools:
    (1) TYPES > int float str list dict
    (2) FUNCTIONS > print() len() input() type() str() int()
    (3) CONSTANTS > True False None
'''

print(dir(__builtins__))

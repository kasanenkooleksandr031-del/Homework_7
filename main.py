import colorama

c = colorama

def first_function():
    pass

class Human:
    pass

first_f = first_function
alex = Human

print(colorama.__name__)
print(c.__name__)

print(first_function.__name__)
print(first_f.__name__)

print(Human.__name__)
print(alex.__name__)

import inspect

print(inspect.ismodule(c))
print(inspect.isclass(c))
print(inspect.isfunction(c))

import sys

print(sys.executable)
print(sys.version)
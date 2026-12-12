#Practice for multiple line
from time import process_time

name = "Romel"
print("Hello! My name is ",name,",", sep="")

print("I'm learning Python.")

age = 30
age = age + 1
print(age)

menu="""multi-line
without
print function"""

print(menu)



def add(num1, num2):
    result = num1 + num2
    print(result)


add_result = add(1, 2)
print(add_result)



def add(num1, num2):
    result = num1 + num2
    return result


add_result = add(1, 2)
print(add_result)
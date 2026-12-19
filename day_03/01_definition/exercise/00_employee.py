from os import name


class Employee:
    def __init__(self): #self = enables the dot function
         print("Employee created")


employee = Employee()
employee.name = "Richard"
employee.employee_id = "E001"
print(employee.name, employee.employee_id)

...
employee2 = Employee()
employee2.name = "Jelly"
employee2.employee_id ="E002"
print(employee2.name, employee2.employee_id)

print("...................")

class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        print(self.name, self.employee_id)

employee = Employee(name="Richard", employee_id="E003")
employee2 = Employee(name="Jelly", employee_id="E004")
employee3 = Employee(name="Roms", employee_id="E005")
employee4 = Employee(name="Herns", employee_id="E006")
print("Please welcome", employee2.name)

print("...................")
class Employee:
    population = 0
    def __init__(self, name):
        Employee.population +=1
        self.name = name
        self.employee_id = Employee.population


employee = Employee(name="Richard")
employee2 = Employee(name="Jelly")
employee3 = Employee(name="Roms")
employee4 = Employee(name="Herns")

print(employee.name, employee.employee_id)


# Object
# >>> data + can interact with data
# >>> attributes + method


class Employee:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def __st__(self):
        return f"Employee {self.name} with tasks: {self.tasks}"

    def work(self, task):
        self.tasks.append(task)

employee = Employee("Romel")
employee.work("slides")
print(employee)




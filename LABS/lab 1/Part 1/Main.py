from Employee import Employee
from Manager import Manager

e1 = Employee(clearance=3, salary = 120000)
e2 = Employee("Linda Thompson", salary=80000)
e3 = Employee("Ari Cazares", 4, 125000)
m = Manager("Kai Gon", 10, 200000, [e1, e2, e3])

print(e1)
print(e2)
print(e3)
print(m)
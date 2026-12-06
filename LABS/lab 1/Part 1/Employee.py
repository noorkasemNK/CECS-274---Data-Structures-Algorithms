class Employee:
    employee_id = 6563343

    def __init__(self, name: str = "J Doe", clearance: int = 0, salary: float = 0):
        """
        initializes an Employee object with name, clearance level, and salary.
        Employee ID number is auto-generated.
            INPUT:
                - name: the name of this Employee as a string, defaults to
                        "J Doe" if not provided
                - clearance: the level of clearance this Employee has, as an int
                - salary: the annual salary of this Employee as a float
        """
        self.name = name
        self.salary = salary
        self.clearance = clearance
        self.id = Employee.employee_id
        Employee.update_id()

    def get_salary(self) -> float:
        """
        returns the salary of this Employee as a float
        """
        return self.salary

    def set_salary(self, salary: float):
        """
        updates the salary of this Employee to the given salary
            INPUT:
                - salary: the new salary as a double
        """
        self.salary = salary
        return

    def set_clearance(self, clearance: int):
        """
        updates the clearances of this Employee to the given clearance level
            INPUT:
                - clearance: the new clearance level, as an int
        """
        self.clearance = clearance
        return

    def __str__(self):
        """
        returns the string representation of this Employee, containing the name,
        employee number, and clearance level
        """
        return "-" * 30 + f"\nName: {self.name}\nEmpl. #:{self.id}\nClearance Level: {self.clearance}"

    def update_id(  ):
        Employee.employee_id += 1
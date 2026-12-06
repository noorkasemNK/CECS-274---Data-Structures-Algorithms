from Employee import Employee


class Manager(Employee):

    def __init__(self, name: str, clearance: int, salary: float, in_charge_of: list):
        """
        initializes a Manager with a given name, clearance, salary, and list of
        Employee objects this manager oversees
        """
        # this is the syntax for initializing attributes from the Employee class
        super().__init__(name, clearance, salary)
        self.employees = in_charge_of

    def update_employee_salary(self, employee_id: int, new_salary: float):
        """
        updates the salary of  the employee with the given id number;
        raises exception if this manager does not oversee the given employee
            INPUT:
                - employee_id: the integer employee number
                - new_salary: the new salary as a float
            OUTPUT:
                returns the modified Employee object
        """
        employee = self.access_employee(employee_id)
        if employee is None:
            raise Exception("Restricted Access: You do not have access to this employee")
        employee.set_salary(new_salary)
        return employee

    def update_employee_clearance(self, employee_id: int, new_clearance: int):
        """
        updates the clearance of  the employee with the given id number;
        raises exception if this manager does not oversee the given employee
            INPUT:
                - employee_id: the integer employee number
                - new_clearance: the new clearance as an int
            OUTPUT:
                returns the modified Employee object
        """
        employee = self.access_employee(employee_id)
        if employee is None:
            raise Exception("Restricted Access: You do not have access to this employee")
        employee.set_clearance(new_clearance)
        return employee

    def access_employee(self, employee_id: int):
        """
        returns the Employee object matching the given employee number
        if this manager oversees the given employee; otherwise returns None
            INPUT:
                - employee_id: the integer employee number
            OUTPUT:
                returns the modified Employee object if this manager oversees it,
                None otherwise
        """
        for employee in self.employees:
            if employee.id == employee_id:
                return employee
        return None

    def __str__(self):
        """
        returns a string representation of this Manager object that includes the
        name, employee numer, clearance level, and list of employees it oversees
        """
        employees_str = "\n\nManager of:\n"
        for empl in self.employees:
            employees_str += str.format(f"\tName: %-30s Empl. #: {empl.id}\n" % empl.name)
        manager_str = super().__str__()
        return manager_str + employees_str
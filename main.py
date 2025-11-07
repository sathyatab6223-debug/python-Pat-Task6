"""Task 1 Banks  Account"""
# Base class
class BankAccount:
    def __init__(self, account_number):
        self.account_number = account_number
        self.__balance = 0   # private variable (encapsulated)

    # --- Getter for balance ---
    @property
    def balance(self):
        return self.__balance

    # --- Setter for balance ---
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

    # --- Deposit method ---
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    # --- Withdraw method ---
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.__balance:
            print(" Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrawn {amount}. Remaining balance: {self.__balance}")


# -------------------------------------------------------
# Subclass 1: SavingsAccount
# -------------------------------------------------------
class SavingsAccount(BankAccount):
    interest_rate = 5  # percent

    def __init__(self, account_number, years_of_deposit):
        super().__init__(account_number)
        self.account_type = "Savings Account"
        self.years_of_deposit = years_of_deposit

    def calculate_interest(self):
        interest_earned = (self.balance * self.interest_rate * self.years_of_deposit) / 100
        print(f"Interest earned: {interest_earned}")
        # update balance using setter
        self.balance = self.balance + interest_earned
        print(f"After adding interest, new balance: {self.balance}")


# -------------------------------------------------------
# Subclass 2: CurrentAccount
# -------------------------------------------------------
class CurrentAccount(BankAccount):
    minimum_balance = 5000

    def __init__(self, account_number):
        super().__init__(account_number)
        self.account_type = "Current Account"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")

        # check minimum balance requirement
        if self.balance - amount < self.minimum_balance:
            print("Cannot withdraw. Minimum balance requirement not met.")
        else:
            self.balance = self.balance - amount
            print(f"Withdrawn {amount}. Remaining balance: {self.balance}")


# -------------------------------------------------------
# --- Testing the classes ---
# -------------------------------------------------------

# Savings Account Example
print("---- Savings Account ----")
s1 = SavingsAccount(account_number=123456, years_of_deposit=3)
s1.deposit(10000)
s1.calculate_interest()

# Current Account Example
print("\n---- Current Account ----")
c1 = CurrentAccount(account_number=987654)
c1.deposit(10000)
c1.withdraw(4000)   # OK (maintains min balance)
c1.withdraw(6000)   #  Violates min balance

print("--------------------------------------------------")
"""Task2 Employee management  """
# Base class representing a generic Employee
class Employee:
    def __init__(self, employee_nmae, salary):
        # Public attribute for storing employee name
        self.employeename = employee_nmae
        # Private variable for base salary (encapsulation)
        self.__base_salary = salary

    # Getter method to access private salary variable
    @property
    def salary(self):
        return self.__base_salary

    # Setter method to update private salary variable
    @salary.setter
    def salary(self, value):
        self.__base_salary = value

    # Base method to be overridden by subclasses (demonstrates polymorphism)
    def calculate_salary(self):
        pass


# -----------------------------------------------------
# Subclass: RegularEmployee (inherits from Employee)
# -----------------------------------------------------
class RegularEmployee(Employee):
    def __init__(self, employee_nmae, salary):
        # Call the base class constructor
        super().__init__(employee_nmae, salary)
        # Additional attributes specific to regular employees
        self.hra = self.salary * 0.20                 # House Rent Allowance
        self.trans_allowance = 2000                   # Transportation Allowance
        self.otherallowance = 1000                    # Miscellaneous Allowances
        self.pf = self.salary * 0.12                  # Provident Fund deduction
        self.tax = self.salary * 0.10                 # Income Tax deduction

    # Overriding base method to calculate total salary
    def calculate_salary(self):
        total_salary = (
            (self.salary + self.hra + self.trans_allowance + self.otherallowance)
            - (self.pf + self.tax)
        )
        return f"Regular Employee Salary: {total_salary}"


# -----------------------------------------------------
# Subclass: ContractEmployee (inherits from Employee)
# -----------------------------------------------------
class ContractEmployee(Employee):
    def __init__(self, employee_nmae, salary):
        # Initialize base employee attributes
        super().__init__(employee_nmae, salary)

    # Overriding calculate_salary() for contract-based employees
    # Contract salary = Daily rate × Days worked
    def calculate_salary(self, days_worked):
        total_salary = self.salary * days_worked
        return f"Contract Employee Salary: {total_salary}"


# -----------------------------------------------------
# Subclass: Manager (inherits from Employee)
# -----------------------------------------------------
class Manager(Employee):
    def __init__(self, employee_nmae, salary):
        # Initialize base class attributes
        super().__init__(employee_nmae, salary)
        # Additional components specific to Manager role
        self.hra = self.salary * 0.30                 # Higher HRA for managers
        self.trans_allowance = 5000                   # Transportation Allowance
        self.specialallowance = 2000                  # Special Allowance
        self.medical = 5000                           # Medical Allowance
        self.pf = self.salary * 0.12                  # Provident Fund deduction
        self.tax = self.salary * 0.10                 # Income Tax deduction

    # Overriding calculate_salary() for Manager
    # Includes performance bonus in calculation
    def calculate_salary(self, performancebonus):
        total_salary = (
            (self.salary + self.hra + self.trans_allowance + self.specialallowance + performancebonus)
            - (self.pf + self.tax)
        )
        return f"Manager Salary: {total_salary}"


# -----------------------------------------------------
# Example usage (demonstrates inheritance and polymorphism)
# -----------------------------------------------------

# Creating different types of employee objects
regular_emp = RegularEmployee(employee_nmae="rambo", salary=25000)
contract_emp = ContractEmployee(employee_nmae="john", salary=500)
manager_emp = Manager(employee_nmae="dravid", salary=50000)

# Calling overridden calculate_salary() for each employee type
print(regular_emp.calculate_salary())           # Uses RegularEmployee version
print(contract_emp.calculate_salary(25))        # Uses ContractEmployee version
print(manager_emp.calculate_salary(5000))       # Uses Manager version


print("--------------------------------------------------")
"""Task 3  vehicle rental """
# Base class representing a generic vehicle
class Vehicle:
    def __init__(self, model):
        # Public attribute for model name
        self.model = model
        # Encapsulated rental rate (can be accessed/modified through getter/setter if needed)
        self.rentalrate = 0

    # Base method (to be overridden by subclasses)
    def calculate_rental(self):
        pass


# -----------------------------------------------------
# Subclass for Car - inherits from Vehicle
# -----------------------------------------------------
class Car(Vehicle):
    def __init__(self, model):
        # Call parent class constructor
        super().__init__(model)
        # Specific rate details for Car
        self.daily_rate = 50
        self.hourly_rate = 8
        self.per_km = 0.15
        self.insurance = 15

    # Overriding the base method (polymorphism)
    def calculate_rental(self, days, hours, km):
        # Formula to calculate rental for a Car
        self.rentalrate = (
            (self.daily_rate * days)
            + (self.hourly_rate * hours)
            + (self.per_km * km)
            + self.insurance
        )
        return f"Total rental for Car ({self.model}) is {self.rentalrate}"


# -----------------------------------------------------
# Subclass for Bike - inherits from Vehicle
# -----------------------------------------------------
class Bike(Vehicle):
    def __init__(self, model):
        super().__init__(model)
        # Specific rate details for Bike
        self.daily_rate = 20
        self.hourly_rate = 3
        self.per_km = 0.08
        self.insurance = 8

    # Overriding method for Bike rental calculation
    def calculate_rental(self, days, hours, km):
        self.rentalrate = (
            (self.daily_rate * days)
            + (self.hourly_rate * hours)
            + (self.per_km * km)
            + self.insurance
        )
        return f"Total rental for Bike ({self.model}) is {self.rentalrate}"


# -----------------------------------------------------
# Subclass for Truck - inherits from Vehicle
# -----------------------------------------------------
class Truck(Vehicle):
    def __init__(self, model):
        super().__init__(model)
        # Specific rate details for Truck
        self.daily_rate = 100
        self.hourly_rate = 15
        self.per_km = 0.25
        self.insurance = 25

    # Overriding method for Truck rental calculation
    def calculate_rental(self, days, hours, km):
        self.rentalrate = (
            (self.daily_rate * days)
            + (self.hourly_rate * hours)
            + (self.per_km * km)
            + self.insurance
        )
        return f"Total rental for Truck ({self.model}) is {self.rentalrate}"


# -----------------------------------------------------
# Example usage - demonstrating polymorphism
# -----------------------------------------------------

# Creating objects for different vehicle types
car = Car(model="Kia Carnival")
truck = Truck(model="Scania")
bike = Bike(model="Honda CB100")

# Calling overridden methods (runtime polymorphism)
print(car.calculate_rental(0, 5, 10))       # Uses Car's version
print(truck.calculate_rental(3, 6, 100))    # Uses Truck's version
print(bike.calculate_rental(1, 5.5, 2.5))   # Uses Bike's version

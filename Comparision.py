
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __gt__(self, other):
        return self.salary > other.salary

    def __lt__(self, other):
        return self.salary < other.salary

if __name__ == "__main__":

    e1 = Employee("Alice", 60000)
    e2 = Employee("Bob", 50000)

    print("e1 > e2:", e1 > e2)
    print("e1 < e2:", e1 < e2)

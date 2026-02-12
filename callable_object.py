
class Calculator:

    def __call__(self, a, b):
        return a + b

if __name__ == "__main__":

    obj = Calculator()

    result = obj(10, 20)

    print("Sum:", result)

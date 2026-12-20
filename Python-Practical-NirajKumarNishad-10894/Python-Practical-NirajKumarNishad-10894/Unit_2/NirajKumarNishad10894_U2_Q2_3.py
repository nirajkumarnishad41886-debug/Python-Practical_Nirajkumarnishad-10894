# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative real number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "+": return value + second
    if operation == "-": return value - second
    if operation == "*": return value * second
    if operation == "/": return value / second
    if operation == "pow": return value ** second
    if operation == "sqrt":
        if value < 0: raise NegativeSqrtError("Cannot take real square root of a negative value.")
        return math.sqrt(value)
    if operation == "log":
        if value <= 0: raise ValueError("Log input must be positive.")
        return math.log(value)
    if operation == "sin": return math.sin(math.radians(value))
    if operation == "cos": return math.cos(math.radians(value))
    if operation == "tan": return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

while True:
    print("\nOperations: + - * / pow sqrt log sin cos tan | q=quit")
    op = input("Operation: ").strip().lower()
    if op == "q": break
    try:
        a = float(input("First value: "))
        b = None if op in {"sqrt", "log", "sin", "cos", "tan"} else float(input("Second value: "))
        result = calculate(op, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation failed:", error)
    else:
        print("Result:", result)
        history.append(f"{a} {op} {b if b is not None else ''} = {result}")
    finally:
        print("Audit status: calculation attempt completed.")
print("\nValid calculation history:")
for item in history: print(item)

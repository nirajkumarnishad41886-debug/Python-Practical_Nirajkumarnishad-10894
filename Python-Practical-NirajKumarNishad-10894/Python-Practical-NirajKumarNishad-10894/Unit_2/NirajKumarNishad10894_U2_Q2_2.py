# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 2
# Question Number: 2.2

operations = 0

def counted():
    global operations
    operations += 1

def factorial(n):
    counted()
    if n <= 1: return 1
    return n * factorial(n - 1)

def fibonacci(n):
    counted()
    if n <= 0: return 0
    if n == 1: return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    counted()
    if not values: return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    counted()
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def describe(message="Hello", punctuation="!"):
    return message + punctuation

def operation(a, b=2, *, multiplier=1):
    return (a + b) * multiplier

while True:
    print("\n1.Factorial 2.Fibonacci 3.List sum 4.Binary search 5.Data pipeline 6.Scope/examples 0.Exit")
    choice = input("Choice: ")
    if choice == "0": break
    try:
        if choice == "1": print("Factorial:", factorial(int(input("n: "))))
        elif choice == "2":
            n = int(input("Number of terms: "))
            print([fibonacci(i) for i in range(n)])
        elif choice == "3":
            values = list(map(int, input("Numbers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Sorted numbers: ").split()))
            print("Index:", binary_search(values, int(input("Target: "))))
        elif choice == "5":
            values = list(map(float, input("Numbers: ").split()))
            clean = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, map(int, clean)))
            transformed = list(map(lambda x: round(x * 0.9, 2), clean))
            print("Clean:", clean, "Evens:", evens, "Discounted:", transformed)
        elif choice == "6":
            print(describe(), describe(message="Python", punctuation="?"))
            print("Default:", operation(3), "Keyword:", operation(3, 4, multiplier=2))
            local_example = "local variable"
            print(local_example, "| Global operation counter:", operations)
        else: print("Invalid choice.")
    except (ValueError, RecursionError) as error:
        print("Input/error:", error)
print("Total recursive/function operations:", operations)

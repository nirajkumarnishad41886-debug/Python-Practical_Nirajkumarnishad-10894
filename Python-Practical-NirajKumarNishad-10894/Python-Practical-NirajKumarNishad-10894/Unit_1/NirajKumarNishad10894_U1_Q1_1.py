# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 1
# Question Number: 1.1

import math

def prime_check(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(n)
    return sum(int(d) ** len(digits) for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd_lcm(a, b):
    gcd = math.gcd(a, b)
    return gcd, abs(a * b) // gcd if gcd else 0

def pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(i):
            print(i, end=" ")
        print()

while True:
    print("\n1.Prime & factors  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Future option  0.Exit")
    try:
        choice = int(input("Choose option: "))
    except ValueError:
        print("Please enter a valid number.")
        continue
    if choice == 0:
        break
    elif choice == 1:
        n = int(input("Enter integer (>=2): "))
        if n < 2:
            print("Invalid input.")
            continue
        print("Prime:", prime_check(n), "| Factors:", prime_factors(n))
    elif choice == 2:
        n = int(input("Enter non-negative integer: "))
        if n < 0:
            print("Invalid input.")
            continue
        print("Armstrong:", is_armstrong(n), "| Palindrome:", is_palindrome(n))
    elif choice == 3:
        a, b = int(input("First integer: ")), int(input("Second integer: "))
        print("GCD, LCM:", gcd_lcm(a, b))
    elif choice == 4:
        pyramid(int(input("Number of rows: ")))
    elif choice == 5:
        pass
        print("This option is reserved for a future feature.")
    else:
        print("Invalid choice. Try again.")

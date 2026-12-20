# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 1
# Question Number: 1.3

def grade(percent):
    if percent >= 90: return "A"
    if percent >= 80: return "B"
    if percent >= 70: return "C"
    if percent >= 60: return "D"
    return "F"

students = []
n = int(input("Number of students: "))
for _ in range(n):
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {i+1} (out of 100): ")) for i in range(4))
    students.append((roll, name, marks))

print("\nSTUDENT GRADEBOOK")
results = []
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    results.append((name, percentage))
    print(f"{roll:10} {name:20} total={total:6.1f} percentage={percentage:5.1f}% grade={grade(percentage)}")

if students:
    topper = max(students, key=lambda s: sum(s[2]))
    lowest = min(students, key=lambda s: sum(s[2]))
    averages = tuple(sum(s[2][i] for s in students) / len(students) for i in range(4))
    passed_all = sum(all(mark >= 40 for mark in s[2]) for s in students)
    ranked = tuple(name for name, _ in sorted(results, key=lambda x: x[1], reverse=True))
    print("Topper:", topper[1], "| Lowest scorer:", lowest[1])
    print("Subject averages:", averages)
    print("Passing all subjects:", passed_all)
    print("Ranked names:", ranked)

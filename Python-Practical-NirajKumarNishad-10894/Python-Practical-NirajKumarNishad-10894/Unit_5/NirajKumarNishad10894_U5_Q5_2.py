# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

students = [f"Student_{i:02d}" for i in range(1, 26)]
subjects = ["Python", "Math", "English", "Computer", "Aptitude"]
data = {
    "Student": students,
    "Python": [78,82,91,67,88,73,95,62,80,84,71,90,76,69,86,93,64,79,87,72,81,68,92,75,85],
    "Math": [70,85,88,60,79,81,92,66,74,90,68,83,77,72,89,95,61,80,86,69,78,64,91,73,84],
    "English": [82,76,89,71,85,80,94,68,77,88,74,91,79,70,86,92,65,83,90,73,81,67,95,78,87],
    "Computer": [90,84,96,72,88,79,98,70,85,92,76,94,82,74,91,97,68,86,93,75,89,71,95,80,87],
    "Aptitude": [75,80,90,65,82,77,93,61,79,86,70,89,74,68,85,91,63,81,88,72,83,66,94,76,84]
}
df = pd.DataFrame(data)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"
df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()

plt.figure(figsize=(10,6))
bars = plt.bar(subjects, averages, label="Average mark")
plt.title("Average Marks by Subject")
plt.ylabel("Average Marks / 100")
plt.grid(axis="y", alpha=0.3)
plt.legend()
for bar in bars:
    plt.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5, f"{bar.get_height():.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

distribution = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(8,6))
explode = [0.1 if distribution.index[i] == distribution.idxmax() else 0 for i in range(len(distribution))]
plt.pie(distribution.values, labels=distribution.index, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(distribution.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(9,6))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Student percentages")
plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_marks.csv", index=False)
print("Subject averages:\n", averages)
print("Grade distribution:\n", distribution)
print("Saved three high-DPI charts and student_marks.csv")

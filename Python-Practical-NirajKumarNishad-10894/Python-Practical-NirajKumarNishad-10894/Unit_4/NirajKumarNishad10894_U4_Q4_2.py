# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 4
# Question Number: 4.2

import csv, json
import xml.etree.ElementTree as ET
from statistics import mean

csv_file = "records.csv"
records = [
    ["ID","Name","Branch","Score","Status"],
    [1,"Aarav","CSE",88,"Pass"], [2,"Diya","AI",92,"Pass"],
    [3,"Kabir","CSE",67,"Pass"], [4,"Meera","ECE",54,"Pass"],
    [5,"Rohan","AI",39,"Fail"], [6,"Isha","CSE",76,"Pass"],
    [7,"Arjun","ECE",81,"Pass"], [8,"Anaya","AI",95,"Pass"],
    [9,"Dev","CSE",45,"Pass"], [10,"Sara","ECE",32,"Fail"],
    [11,"Vihaan","AI",72,"Pass"], [12,"Tara","CSE",61,"Pass"]
]
with open(csv_file, "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(records)

with open(csv_file, newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))
for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])
summary = {branch: {"mean": mean(scores), "min": min(scores),
                    "max": max(scores), "count": len(scores)}
           for branch, scores in groups.items()}
passed = [row for row in data if row["Score"] >= 40]

with open("cleaned_records.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "records": passed}, file, indent=4)

root_xml = ET.Element("Students")
for row in passed:
    student = ET.SubElement(root_xml, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root_xml).write("cleaned_records.xml", encoding="utf-8", xml_declaration=True)

html = ["<!DOCTYPE html><html><head><title>Student Report</title>",
        "<style>table{border-collapse:collapse}td,th{border:1px solid #555;padding:8px}</style>",
        "</head><body><h1>Passing Student Records</h1><table><tr>"]
html.extend(f"<th>{key}</th>" for key in data[0].keys())
html.append("</tr>")
for row in passed:
    html.append("<tr>" + "".join(f"<td>{row[key]}</td>" for key in row.keys()) + "</tr>")
html.append("</table><h2>Branch Summary</h2><pre>")
html.append(json.dumps(summary, indent=2))
html.append("</pre></body></html>")
with open("student_report.html", "w", encoding="utf-8") as file:
    file.write("\n".join(html))
print("Branch summary:", summary)
print(f"Filtered {len(passed)} passing records.")
print("Created records.csv, cleaned_records.json, cleaned_records.xml, student_report.html")

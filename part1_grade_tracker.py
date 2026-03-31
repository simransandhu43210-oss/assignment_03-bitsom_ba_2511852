### Task 1 - Data parsing and profile cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma", "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair ", "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA", "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ", "roll": "105", "marks_str": "75, 80, 70, 68, 85"}
]

cleaned_students = []

for student in raw_students:
    # Step 1: Clean name
    name = student["name"].strip().title()
    
    # Step 2: Convert roll
    roll = int(student["roll"])
    
    # Step 3: Convert marks
    marks_list = student["marks_str"].split(",")
    marks = []
    
    for m in marks_list:
        marks.append(int(m.strip()))
    
    # Create cleaned dictionary
    cleaned = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    
    cleaned_students.append(cleaned)



for student in cleaned_students:
    words = student["name"].split()
    
    valid = True
    for w in words:
        if not w.isalpha():
           valid = False
    
    if valid:
           print(student["name"], "Valid name")
    else:
           print(student["name"], "Invalid name")



for student in cleaned_students:
    print("=" * 35)
    print(f"Student : {student['name']}")
    print(f"Roll No : {student['roll']}")
    print(f"Marks   : {student['marks']}")
    print("=" * 35)



for student in cleaned_students:
    if student["roll"] == 103:
       print("\nSpecial Output:")
       print(student["name"].upper())
       print(student["name"].lower())

### Task-2 Marks analysis using loopd and conditions

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

for i in range(len(subjects)):
    subject = subjects[i]
    mark = marks[i]

    if mark >= 90:
        grade = "A+"
    elif mark >= 80:
        grade = "A"
    elif mark >= 70:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"\n{subject} - {mark} - {grade}")

total = sum(marks)
average = total / len(marks)

highest_mark = max(marks)
lowest_mark = min(marks)

highest_subject = subjects[marks.index(highest_mark)]
lowest_subject = subjects[marks.index(lowest_mark)]

print("\nTotal:", total)
print("Average:", round(average, 2))
print("Highest:", highest_subject, "-", highest_mark)
print("Lowest:", lowest_subject, "-", lowest_mark)


new_subjects = []
new_marks = []

while True:
    subject = input("Enter subject (or 'done'): ")

    if subject.lower() == "done":
        break

    mark_input = input("Enter marks (0-100): ")

    if not mark_input.isdigit():
        print("Invalid input! Enter numeric value.")
        continue

    mark = int(mark_input)

    if mark < 0 or mark > 100:
        print("Marks should be between 0 and 100.")
        continue

    new_subjects.append(subject)
    new_marks.append(mark)


all_marks = marks + new_marks

print("\nNew subjects added:", len(new_subjects))
print("Updated average:", round(sum(all_marks) / len(all_marks), 2))


### Task - 3 Class performance summary
class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

results = []

for name, marks in class_data:
    avg = sum(marks) / len(marks)
    avg = round(avg, 2)

    if avg >= 60:
        status = "Pass"
    else:
        status = "Fail"

    results.append((name, avg, status))


print("Name               | Average | Status")
print("----------------------------------------")

for name, avg, status in results:
    print(f"{name:<18} | {avg:<7} | {status}")


pass_count = 0
fail_count = 0

topper_name = ""
topper_avg = 0

total_avg = 0

for name, avg, status in results:
    total_avg += avg

    if status == "Pass":
        pass_count += 1
    else:
        fail_count += 1

    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

class_avg = total_avg / len(results)


print("\nPassed:", pass_count)
print("Failed:", fail_count)
print("Topper:", topper_name, "-", topper_avg)
print("Class Average:", round(class_avg, 2))


### Task - 4 String manipulation utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()
print("Step 1:", clean_essay)

title_case = clean_essay.title()
print("\nStep 2:", title_case)

count = clean_essay.count("python")
print("\nStep 3: Count =", count)

replaced = clean_essay.replace("python", "Python @")
print("\nStep 4:", replaced)

sentences = clean_essay.split(". ")
print("\nStep 5:", sentences)

print("\nStep 6:")

for i, sentence in enumerate(sentences, start=1):
    sentence = sentence.strip()

    if not sentence.endswith("."):
        sentence += "."

    print(f"{i}. {sentence}")
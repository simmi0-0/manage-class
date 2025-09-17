#part 1
def make_student(name, scores):
    average_score = sum(scores) / len(scores) if scores else 0
    return {
        "name": name,
        "scores": scores,
        "average": round(average_score, 2)
    }
#part 2
def class_summary(students):
    if not students:
        return {"class_average": 0, "highest_average": 0}
    total_average = int(sum(student["average"] for student in students) / len(students))
    highest_average = int(max(student["average"] for student in students))
    return {
        "class_average": int(total_average),
        "highest_average": int(highest_average)
    }
#part 3 a
student1 = make_student("Alice", [85, 90, 78])
student2 = make_student("Bob", [88, 92, 80])
student3 = make_student("Charlie", [90, 85, 88])
students = [student1, student2, student3]
summary = class_summary(students)
print("Students:", students)
print("Class Summary:", summary)
#part 3 b
make_student("David", [95, 90, 93])
make_student(name="Eve", scores=[70, 75, 80])
make_student("Frank", [60, 65, 70])
make_student(name="Grace", scores=[100, 98, 95])
students = [student1, student2, student3]
summary = class_summary(students)
print("Students:", students)
print("Class Summary:", summary)

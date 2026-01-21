exam_schedule = []

def add_exam():
    course = input("Enter course name: ")
    date = input("Enter exam date: ")
    time = input("Enter exam time: ")
    exam_schedule.append({"course": course, "date": date, "time": time})
    print("Exam scheduled successfully")

def view_exams():
    if not exam_schedule:
        print("No exams scheduled")
    else:
        for exam in exam_schedule:
            print(exam["course"], "-", exam["date"], "-", exam["time"])

def main():
    while True:
        print("1. Add Exam")
        print("2. View Exams")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_exam()
        elif choice == "2":
            view_exams()
        elif choice == "3":
            break
        else:
            print("Invalid option")

main()

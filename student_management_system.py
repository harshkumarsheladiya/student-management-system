# ---------------- Base Class ----------------
class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.name} ({self.email})"


# ---------------- Inheritance ----------------
class Student(Person):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id
        self.enrollments = {}  # {course_code: grade}

    def enroll(self, course):
        if course.code not in self.enrollments:
            self.enrollments[course.code] = None
            course.students.append(self)

    def set_grade(self, course_code, grade):
        if course_code in self.enrollments:
            self.enrollments[course_code] = grade

    def calculate_gpa(self, grade_points, courses):
        total_points = 0
        total_credits = 0
        for code, grade in self.enrollments.items():
            if grade and grade in grade_points and code in courses:
                course = courses[code]
                points = grade_points[grade] * course.credits
                total_points += points
                total_credits += course.credits
        return round(total_points / total_credits, 2) if total_credits > 0 else 0.0

    def __str__(self):
        return f"Student: {self.name}, ID: {self.student_id}, Email: {self.email}"


class Instructor(Person):
    def __init__(self, name, email, department):
        super().__init__(name, email)
        self.department = department

    def __str__(self):
        return f"Instructor: {self.name}, Dept: {self.department}"


# ---------------- Association ----------------
class Course:
    def __init__(self, code, title, credits, instructor=None):
        self.code = code
        self.title = title
        self.credits = credits
        self.instructor = instructor
        self.students = []  # list of Student objects

    def __str__(self):
        return f"{self.code} - {self.title} ({self.credits} credits)"


# ---------------- Management System ----------------
class StudentManagementSystem:
    def __init__(self):
        self.students = {}
        self.instructors = {}
        self.courses = {}

        # Grade to GPA points mapping
        self.grade_points = {
            "A": 4.0,
            "B": 3.0,
            "C": 2.0,
            "D": 1.0,
            "F": 0.0
        }

    # --- Student operations ---
    def add_student(self, name, email, student_id):
        # Prevent adding a student with an existing ID
        if student_id in self.students:
            print("Error: A student with this ID already exists.")
            return
        self.students[student_id] = Student(name, email, student_id)
        print("Student added successfully!")

    def list_students(self):
        if not self.students:
            print("No students found.")
        else:
            for s in self.students.values():
                print(s)

    # --- Instructor operations ---
    def add_instructor(self, name, email, dept, inst_id):
        # Prevent adding an instructor with an existing ID
        if inst_id in self.instructors:
            print("Error: An instructor with this ID already exists.")
            return
        self.instructors[inst_id] = Instructor(name, email, dept)
        print("Instructor added successfully!")

    def list_instructors(self):
        if not self.instructors:
            print("No instructors found.")
        else:
            for i in self.instructors.values():
                print(i)

    # --- Course operations ---
    def add_course(self, code, title, credits, inst_id):
        if code in self.courses:
            print("Error: A course with this code already exists.")
            return
        instructor = self.instructors.get(inst_id)
        if not instructor:
            print("Error: Instructor not found.")
            return
        self.courses[code] = Course(code, title, credits, instructor)
        print("Course added successfully!")

    def list_courses(self):
        if not self.courses:
            print("No courses found.")
        else:
            for c in self.courses.values():
                inst_name = c.instructor.name if c.instructor else "None"
                print(c, "| Instructor:", inst_name)

    # --- Enrollments ---
    def enroll_student(self, student_id, course_code):
        student = self.students.get(student_id)
        course = self.courses.get(course_code)
        if student and course:
            student.enroll(course)
            print(f"{student.name} enrolled in {course.title}")
        else:
            print("Error: Student or Course not found.")

    def assign_grade(self, student_id, course_code, grade):
        student = self.students.get(student_id)
        if student and course_code in student.enrollments:
            if grade in self.grade_points:
                student.set_grade(course_code, grade)
                print(f"Grade {grade} assigned to {student.name} for {course_code}")
            else:
                print("Error: Invalid grade. Use A, B, C, D, F.")
        else:
            print("Error: Student or course not found.")

    def show_student_details(self, student_id):
        student = self.students.get(student_id)
        if not student:
            print("Error: Student not found.")
            return
        print(student)
        for code, grade in student.enrollments.items():
            course = self.courses.get(code)
            cname = f"{course.title} ({course.credits} credits)" if course else code
            print(f"  {code} - {cname} | Grade: {grade if grade else 'Not assigned'}")
        gpa = student.calculate_gpa(self.grade_points, self.courses)
        print("  GPA:", gpa)

    # ---------------- Reports ----------------
    def report_all_gpas(self):
        if not self.students:
            print("No students found.")
            return
        print("\n--- GPA Report ---")
        for s in self.students.values():
            gpa = s.calculate_gpa(self.grade_points, self.courses)
            print(f"{s.student_id} | {s.name} | GPA: {gpa}")

    def report_course_students(self, course_code):
        course = self.courses.get(course_code)
        if not course:
            print("Error: Course not found.")
            return
        print(f"\n--- Students in {course_code} ({course.title}) ---")
        if not course.students:
            print("No students enrolled.")
        for s in course.students:
            grade = s.enrollments.get(course_code)
            print(f"{s.student_id} | {s.name} | Grade: {grade if grade else 'Not assigned'}")

    def report_instructor_courses(self, inst_id):
        instructor = self.instructors.get(inst_id)
        if not instructor:
            print("Error: Instructor not found.")
            return
        print(f"\n--- Courses taught by {instructor.name} ---")
        found = False
        for c in self.courses.values():
            if c.instructor == instructor:
                print(f"{c.code} - {c.title} ({c.credits} credits)")
                found = True
        if not found:
            print("No courses assigned.")


# ---------------- Main Program with Menu ----------------
def main():
    sms = StudentManagementSystem()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Add Instructor")
        print("3. Add Course")
        print("4. Enroll Student in Course")
        print("5. Assign Grade")
        print("6. Show Student Details (with GPA)")
        print("7. List Students")
        print("8. List Instructors")
        print("9. List Courses")
        print("10. Reports Menu")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            sid = input("Student ID: ")
            sms.add_student(name, email, sid)

        elif choice == "2":
            name = input("Name: ")
            email = input("Email: ")
            dept = input("Department: ")
            iid = input("Instructor ID: ")
            sms.add_instructor(name, email, dept, iid)

        elif choice == "3":
            code = input("Course code: ")
            title = input("Course title: ")
            # Added a try-except block to handle ValueError if the user enters a non-integer.
            while True:
                try:
                    credits = int(input("Course credits (e.g. 3, 4): "))
                    break
                except ValueError:
                    print("Invalid input. Please enter a number.")
            iid = input("Instructor ID (must exist): ")
            sms.add_course(code, title, credits, iid)

        elif choice == "4":
            sid = input("Student ID: ")
            code = input("Course code: ")
            sms.enroll_student(sid, code)

        elif choice == "5":
            sid = input("Student ID: ")
            code = input("Course code: ")
            grade = input("Grade (A/B/C/D/F): ").upper()
            sms.assign_grade(sid, code, grade)

        elif choice == "6":
            sid = input("Student ID: ")
            sms.show_student_details(sid)

        elif choice == "7":
            sms.list_students()

        elif choice == "8":
            sms.list_instructors()

        elif choice == "9":
            sms.list_courses()

        elif choice == "10":
            while True:
                print("\n===== Reports Menu =====")
                print("1. List all students with GPA")
                print("2. List all students in a course")
                print("3. List all courses taught by an instructor")
                print("0. Back to Main Menu")
                rchoice = input("Enter choice: ")

                if rchoice == "1":
                    sms.report_all_gpas()
                elif rchoice == "2":
                    code = input("Course code: ")
                    sms.report_course_students(code)
                elif rchoice == "3":
                    iid = input("Instructor ID: ")
                    sms.report_instructor_courses(iid)
                elif rchoice == "0":
                    break
                else:
                    print("Invalid choice.")

        elif choice == "0":
            print("Exiting system... Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

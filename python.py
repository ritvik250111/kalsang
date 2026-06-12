import re


class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.grades = grades
        
       
        if self.is_valid_email(email):
            self.email = email
        else:
            self.email = None
            print(f"Warning: Invalid email format provided for {self.name} -> '{email}'")

    def add_grade(self, grade):
        """Adds a new grade to the student's grades list."""
        self.grades.append(grade)

    def average_grade(self):
        """Calculates and returns the average of all grades."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        """Prints the student's details."""
        print(f"Name: {self.name} | Email: {self.email} | Grades: {self.grades}")


    def grades_tuple(self):
        """Returns the list of grades converted into a tuple."""
        return tuple(self.grades)


    @staticmethod
    def is_valid_email(email):
        """Uses regular expressions to validate name@domain.com format."""
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        return bool(re.match(pattern, email))



print("PART 2: WORKING WITH OBJECTS")


student1 = Student("ritvik", "ritvik@domain.com", [85, 92, 78])
student2 = Student("kalsang", "kalsang@domain.com", [88, 79])
student3 = Student("Chutya", "chutya@domain.com", [95, 90, 85])


students = [student1, student2, student3]


student1.add_grade(88)
student1.add_grade(94)

student2.add_grade(82)
student2.add_grade(91)

student3.add_grade(89)
student3.add_grade(96)


for student in students:
    student.display_info()
    print(f"Average Grade: {student.average_grade():.2f}\n")



print("PART 3: DICTIONARY & SET INTEGRATION")


student_dict = {student.email: student for student in students}

def get_student_by_email(email):
    """Retrieves a student safely using dictionary .get()."""
    return student_dict.get(email, "Student not found.")

retrieved_student = get_student_by_email("alice@domain.com")
if isinstance(retrieved_student, Student):
    print(f"Successfully retrieved student: {retrieved_student.name}")


all_unique_grades = set()
for student in students:
    all_unique_grades.update(student.grades) # .update() adds multiple elements to a set

print(f"Unique grades across all students: {all_unique_grades}\n")



print("PART 4: TUPLE PRACTICE")


alice_grades_tuple = student1.grades_tuple()
print(f"Alice's grades as a tuple: {alice_grades_tuple}")


try:
    print("Attempting to change the first grade in the tuple to 100...")
    alice_grades_tuple[0] = 100
except TypeError as e:
    print(f"Exception caught! Tuples are immutable: {e}\n")



print(" PART 5: LIST OPERATIONS ")

for student in students:
    removed_grade = student.grades.pop()
    print(f"Removed the last grade ({removed_grade}) from {student.name}'s record.")
    if student.grades:
        first_grade = student.grades[0]
        last_grade = student.grades[-1]
        num_grades = len(student.grades)
        
        print(f"  -> First Grade: {first_grade}")
        print(f"  -> Current Last Grade: {last_grade}")
        print(f"  -> Total Number of Grades: {num_grades}\n")



print("PART 6: BONUS TASKS")

invalid_student = Student("Dave Invalid", "dave-at-domain.com", [80, 85])

grades_above_90 = 0
for student in students:
    for grade in student.grades: # Notice we use current grades (after the .pop() execution)
        if grade > 90:
            grades_above_90 += 1

print(f"\nTotal number of grades strictly above 90 across all students: {grades_above_90}")
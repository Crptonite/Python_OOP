import json

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}  # Dictionary: subject -> marks

    def add_grade(self, subject, mark):
        """Add or update a grade for a subject."""
        self.grades[subject] = mark

    def get_average(self):
        """Return average of all grades."""
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def get_highest_subject(self):
        """Return the subject with the highest mark."""
        if not self.grades:
            return None
        return max(self.grades, key=self.grades.get)

    def to_dict(self):
        """Return student data as a dictionary."""
        return {
            "name": self.name,
            "student_id": self.student_id,
            "grades": self.grades
        }


class School:
    def __init__(self):
        self.students = {}  # student_id -> Student object

    def add_student(self, student):
        """Add a new student to the school."""
        self.students[student.student_id] = student

    def get_top_student(self):
        """Return the name of the student with the highest average."""
        if not self.students:
            return None

        top_student = max(self.students.values(), key=lambda s: s.get_average())
        return top_student.name

    def save_to_json(self, filename):
        """Save all students' data to a JSON file."""
        data = {sid: student.to_dict() for sid, student in self.students.items()}
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Data saved to {filename}")


# ------------------- TESTING -------------------
if __name__ == "__main__":
    # Create students
    s1 = Student("Alice", 101)
    s1.add_grade("Math", 88)
    s1.add_grade("Science", 92)

    s2 = Student("Bob", 102)
    s2.add_grade("Math", 75)
    s2.add_grade("Science", 80)
    s2.add_grade("English", 90)

    # Add to school
    school = School()
    school.add_student(s1)
    school.add_student(s2)

    # Display results
    print("Top student:", school.get_top_student())
    print("Alice's highest subject:", s1.get_highest_subject())
    print("Bob's average:", s2.get_average())

    # Save to file
    school.save_to_json("students.json")

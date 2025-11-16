class Student:
    def __init__(self, admin_no, name, score):
        self.__admin_no = admin_no
        self.__name = name
        self.__score = self.validate_score(score)

    # Accessor methods
    def get_admin_no(self):
        return self.__admin_no

    def get_name(self):
        return self.__name

    def get_score(self):
        return self.__score

    # Mutator methods
    def set_admin_no(self, admin_no):
        self.__admin_no = admin_no

    def set_name(self, name):
        self.__name = name

    def set_score(self, score):
        self.__score = self.validate_score(score)

    # Validation for score
    def validate_score(self, score):
        while True:
            # Check if it's all digits
            if not str(score).isdigit():
                print("❌ Error: Score must be digits only.")
            else:
                score = int(score)
                # Check if within range
                if 0 <= score <= 100:
                    return score
                else:
                    print("❌ Error: Score must be between 0 and 100.")
            score = input("Please enter a valid score (0–100): ")


# ---------- MAIN PROGRAM ----------
def main():
    students = {}

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Create Student")
        print("2. Retrieve Student")
        print("3. Update Student")
        print("4. Quit")

        choice = input("Enter your choice (1–4): ")

        if choice == "1":
            admin_no = input("Enter Admin No: ")
            name = input("Enter Name: ")
            score = input("Enter Score: ")
            student = Student(admin_no, name, score)
            students[admin_no] = student
            print(f"✅ Student '{name}' created successfully!")

        elif choice == "2":
            admin_no = input("Enter Admin No to retrieve: ")
            if admin_no in students:
                student = students[admin_no]
                print("\n--- STUDENT DETAILS ---")
                print(f"Admin No: {student.get_admin_no()}")
                print(f"Name    : {student.get_name()}")
                print(f"Score   : {student.get_score()}")
            else:
                print("❌ Student not found!")

        elif choice == "3":
            admin_no = input("Enter Admin No to update: ")
            if admin_no in students:
                student = students[admin_no]
                print("\nUpdate Options:")
                print("1. Name")
                print("2. Score")
                update_choice = input("Enter your choice (1–2): ")

                if update_choice == "1":
                    new_name = input("Enter new name: ")
                    student.set_name(new_name)
                    print("✅ Name updated successfully!")
                elif update_choice == "2":
                    new_score = input("Enter new score: ")
                    student.set_score(new_score)
                    print("✅ Score updated successfully!")
                else:
                    print("❌ Invalid option.")
            else:
                print("❌ Student not found!")

        elif choice == "4":
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please enter 1–4.")


if __name__ == "__main__":
    main()

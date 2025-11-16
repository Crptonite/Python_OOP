class Competitor:
    def __init__(self, competitor_no, name, score):
        self.__competitor_no = competitor_no
        self.__name = name
        self.__score = self.validate_score(score)

    # Accessor methods
    def get_competitor_no(self):
        return self.__competitor_no

    def get_name(self):
        return self.__name

    def get_score(self):
        return self.__score

    # Mutator methods
    def set_name(self, name):
        self.__name = name

    def set_score(self, score):
        self.__score = self.validate_score(score)

    # Validation method for score
    def validate_score(self, score):
        while True:
            if not str(score).isdigit():
                print("❌ Error: Score must be digits only.")
            else:
                score = int(score)
                if 0 <= score <= 100:
                    return score
                else:
                    print("❌ Error: Score must be between 0 and 100.")
            score = input("Please enter a valid score (0–100): ")


class Competition:
    def __init__(self, name):
        self.__name = name
        self.__competitor_dict = {}  # key: competitor_no, value: Competitor object
        self.__next_no = 1  # running number for competitors

    # Accessors
    def get_name(self):
        return self.__name

    def get_competitor_dict(self):
        return self.__competitor_dict

    # Mutators
    def set_name(self, name):
        self.__name = name

    # Add a competitor
    def add_competitor(self, name, score):
        competitor = Competitor(self.__next_no, name, score)
        self.__competitor_dict[self.__next_no] = competitor
        print(f"✅ Competitor '{name}' (No: {self.__next_no}) added successfully!")
        self.__next_no += 1

    # Retrieve a competitor by number
    def retrieve_competitor(self, competitor_no):
        return self.__competitor_dict.get(competitor_no, None)

    # Update a competitor
    def update_competitor(self, competitor_no):
        competitor = self.__competitor_dict.get(competitor_no)
        if competitor:
            print("\nUpdate Options:")
            print("1. Name")
            print("2. Score")
            choice = input("Enter your choice (1–2): ")

            if choice == "1":
                new_name = input("Enter new name: ")
                competitor.set_name(new_name)
                print("✅ Name updated successfully!")
            elif choice == "2":
                new_score = input("Enter new score: ")
                competitor.set_score(new_score)
                print("✅ Score updated successfully!")
            else:
                print("❌ Invalid option.")
        else:
            print("❌ Competitor not found!")


# ---------- MAIN PROGRAM ----------
def main():
    print("===== COMPETITION MANAGEMENT SYSTEM =====")
    competition_name = input("Enter competition name: ")
    competition = Competition(competition_name)

    while True:
        print(f"\n===== {competition.get_name().upper()} MENU =====")
        print("1. Create Competitor")
        print("2. Retrieve Competitor")
        print("3. Update Competitor")
        print("4. Quit")

        choice = input("Enter your choice (1–4): ")

        if choice == "1":
            name = input("Enter Competitor Name: ")
            score = input("Enter Score: ")
            competition.add_competitor(name, score)

        elif choice == "2":
            comp_no = input("Enter Competitor Number to retrieve: ")
            if not comp_no.isdigit():
                print("❌ Invalid input. Must be a number.")
                continue
            comp_no = int(comp_no)
            competitor = competition.retrieve_competitor(comp_no)
            if competitor:
                print("\n--- COMPETITOR DETAILS ---")
                print(f"Competitor No: {competitor.get_competitor_no()}")
                print(f"Name         : {competitor.get_name()}")
                print(f"Score        : {competitor.get_score()}")
            else:
                print("❌ Competitor not found!")

        elif choice == "3":
            comp_no = input("Enter Competitor Number to update: ")
            if not comp_no.isdigit():
                print("❌ Invalid input. Must be a number.")
                continue
            comp_no = int(comp_no)
            competition.update_competitor(comp_no)

        elif choice == "4":
            print("👋 Exiting program... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please enter 1–4.")


if __name__ == "__main__":
    main()

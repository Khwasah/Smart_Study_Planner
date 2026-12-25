import json 
import os

FILE_NAME = "student.json"


print("..............Smart Study Planner is RUnnning.................... ")


class study_schedule:
    """A simple console-based smart study planner."""

    def __init__(self):
        subject_input = input(
            "Enter the subjects you want to add (separate them with spaces): "
        ).strip().upper()
        self.subjects = subject_input.split() if subject_input else []
        self.name = input("Enter your lovely 💕 name please: ").strip().upper()
        self.schedule = None

    def smart_studyplanner(self):
        """Add more subjects after validating the user's Yes/No response."""
        while True:
            add_more = input(
                "Do you want to add more subjects? (Yes or No): "
            ).strip().lower()

            if add_more == "no":
                return
            if add_more == "yes":
                additions = input(
                    "Enter additional subjects (separated with spaces): "
                ).strip().split()
                for subject in additions:
                    if subject not in self.subjects:
                        self.subjects.append(subject)
                return

            print("Please enter Yes or No 😊")

    def study_schedule(self):
        """Collect a schedule description and a valid positive study duration."""
        description = input("Enter the study schedule: ").strip()

        while True:
            try:
                hours = int(input("Enter the amount of hours you want to focus on: ").strip())
                if hours <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a valid positive whole number of hours.")

        self.schedule = {
            "Name": self.name,
            "Subjects": list(self.subjects),
            "Study schedule": description,
            "Hours of study": hours,
        }
        print("Thank you")
        return self.schedule

    def view_subjects(self):
        """Display the saved schedule or confirm that it was kept private."""
        while True:
            wanna_view = input("View the schedule? (Yes or No): ").strip().lower()
            if wanna_view == "yes":
                print("\nName:", self.name)
                print("Subjects:", " ".join(self.subjects) if self.subjects else "None")
                if self.schedule:
                    print("Study schedule:", self.schedule["Study schedule"])
                    print("Hours of study:", self.schedule["Hours of study"])
                else:
                    print("Study schedule: Not set")
                return
            if wanna_view == "no":
                print("Schedule saved without displaying")
                return

            print("Please enter Yes or No 😊")

    def save_data(self):
        student_data = {
            "Name" : self.name ,
            "Subjects" : self.subjects ,
            "Schedule" : self.schedule ,

        }
        with open(FILE_NAME,"w") as file :
             json.dump(student_data,file,indent = 4)



    def load_data(self):
        if os.path.exists("student.json"):
                    with open("student.json","r") as file :
                             student_data = json.load(file)
        else:
             return None 




    def run(self):
        """Run the interactive planner until the user chooses to stop."""
        while True:
            self.smart_studyplanner()
            self.study_schedule()
            self.save_data()
            self.view_subjects()

            continue_planning = input(
                "Do you want to continue or not? (Yes or No): "
            ).strip().lower()
            if continue_planning != "yes":
                break


planner = study_schedule()
planner.run()


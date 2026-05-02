import datetime
class Assignment: # Creating a class named Assignment
    def __init__(self): # Constructor initializes an empty dictionary to store courses and assignments
        self.dictionary = {}
        # The structure of the dicitionary is {course_1: {task: {Due Date: date_time, Completed: True/False}, task_2: {...}}}
    def main_menu(self): # Function to display the main menu and handle user inputs
        while True: # Infinite loop to keep displaying the menu with different options until user decides to quit
            print("\nOptions: ") 
            print("a - Add Course")
            print("d - Delete Course")
            print("e - Add/Delete/Edit Assignment")
            print("v - View Courses")
            print("c - View Assignments in a Course")
            print("s - Search Assignment")
            print("r - View assignment sorted by due date")
            print("l - Load schedule from file")
            print("w - Save schedule to file")
            print("x - Save schedule to text file")
            print("m - Mark assignment as complete/incomplete")
            print("q - Quit")
            choice = input("Enter your choice: ").strip().lower() # Takes user input and the strip function removes any trailing spaces and lower function converts it to lowercase
            if choice == "a": # Depending on user input it calls the respective functions
                course = input("Enter the course name to add: ")
                self.add_course(course) 
            elif choice == "d":
                choice_course = input("Enter the name of the course to delete: ")
                self.delete_course(choice_course)
            elif choice == "e":
                course = input("Enter course name to add/delete/edit assignment: ")
                action = input("Enter 'a' to add, 'd' to delete assignment, or 'e' to edit assignment :  ").strip().lower()
                if action == "a":
                    self.add_assignment(course)
                elif action == "d":
                    self.delete_assignment(course)
                elif action == "e":
                    self.edit_assignment(course)
                else:
                    print("Invalid input")
            elif choice == "v":
                self.view_course()
            elif choice == "c":
                self.view_assignments(input("Enter the course name to view assignments: "))
            elif choice == "s":
                self.search_assignments(input("Enter the assignment name to search: "))
            elif choice == "r":
                self.sort_assignments(input("Enter the course name to sort assignments: "))
            elif choice == "l":
                self.load_from_file()
            elif choice == "m":
                self.marking_complete()
            elif choice == "w":
                self.save_to_file()
            elif choice == "q":
                break
            elif choice == "x":
                self.schedule_file()
            else:
                print("Invalid input, try again")
    def format_course(self,course): # Function to format course name
        return course.strip() # Removes leading and trailing spaces from course name
    
    def add_course(self,course): # Function adds a course to the dictionary
        course = self.format_course(course)
        if course == "": # Check for empty input
            print("Input can not be empty")
            return
        if course in self.dictionary: # Check if course already exists
            print(f"{course} already exists")
            return
        self.dictionary[course] = {} # Initialize an empty dictionary for assignments to be added later
        print(f"{course} course added successfully")

    def delete_course(self,course): # Function to delete a course from the dictionary
        course = self.format_course(course)
        if course not in self.dictionary: # Checks if course does not exist
            print(f"{course} does not exist")
            return

        del self.dictionary[course]
        print(f"{course} was deleted successfully")
    
    def add_assignment(self,course): # Function to add an assignment to a course
        course = self.format_course(course)
        if course not in self.dictionary: # Checks if course does not exist
            print(f"{course} does not exist")
            return
        task = input("Enter the name of the task you want to add: ").strip()
        if not task: # Checks for empty input
            print("Input can not be empty")
            return
        if task in self.dictionary[course]: # Checks if assignment already exists
            print(f"{task} already exists in {course}")
            return
        try: # Takes user input for the date and time for the assignment
            year = int(input("Enter the due year (YYYY): ")) # Converts the string input to an integer to be used in datetime object
            month = int(input("Enter the due month (MM): "))
            day = int(input("Enter the due day (DD): "))
            hour = int(input("Enter the due hour (24 - Hour format): "))
            minute = int(input("Enter the due minute: "))
            due_date = datetime.datetime(year, month, day, hour, minute)
            due_date_formatted = due_date.strftime("%Y-%m-%d %H:%M") # Formats the date and time object into a readable string
        except ValueError: # Handles invalid date or time input by user
            print("Invalid input")
            return
        self.dictionary[course][task] = {"Due Date": due_date_formatted, "Completed": False} # Adds the assignment to the course in the form of a nested dictionary
        print(f"{task} added successfully to {course}")

    def delete_assignment(self,course): # Function to delete an assignment from a course
        course = self.format_course(course)
        task = input("Enter the name of the task you want to delete: ").strip()
        if course not in self.dictionary: # Checks if course does not exist
            print(f"{course} does not exist")
            return
        if task not in self.dictionary[course]: # Checks if assignment does not exist in the course
            print(f"{task} does not exist in {course}")
            return
        del self.dictionary[course][task] #Uses del function to remove assignment from the course
        print(f"{task} deleted successfully from {course}")
    
    def edit_assignment(self,course): # Function to edit an assignment's due date
        course = self.format_course(course)
        if course not in self.dictionary: # Checks if course does not exist
            print(f"{course} does not exist")
            return
        task = input("Enter the assignment name to edit: ").strip()
        if task not in self.dictionary[course]: # Checks if assignment does not exist in the course
            print("Assignment does not exist")
            return
        try: # Takes user input for the new date and time for the assignment
            year = int(input("Enter the due year (YYYY): ")) 
            month = int(input("Enter the due month (MM): "))
            day = int(input("Enter the due day (DD): "))
            hour = int(input("Enter the due hour (24 - Hour format): "))
            minute = int(input("Enter the due minute: "))
            due = datetime.datetime(year, month, day, hour, minute)
        except ValueError:
            print("Invalid input")
            return
        self.dictionary[course][task]['Due Date'] = due.strftime("%Y-%m-%d %H:%M") # 
        print("Task updated successfully")

    def marking_complete(self): # Function to mark an assignment as complete or incomplete
        course = input("Enter the course name: ").strip()
        course = self.format_course(course)
        if course not in self.dictionary: # Checks whether the course already exists or not
            print(f"{course} does not exist")
            return
        
        task = input("Enter the assignment name to mark as complete: ").strip()
        if task not in self.dictionary[course]: # Checks whether the assignment exists in the course
            print("Assignment does not exist")
            return
        stats = self.dictionary[course][task] 

        if self.is_overdue(course,task): # Calls the is_overdue function to check if the assignment is overdue
            print(f"This assignment is overdue, cannot mark as complete")
            return
        current = stats['Completed'] # Gets the current status of the assignment
        print(f"Current status of task {'Completed' if current else 'Not Completed'}")
        choice = input("Enter 'c'to mark as complete or 'i' to mark as incomplete:   ").strip().lower() # Takes user input for marking assignment as complete or incomplete
        if choice == "c": # Depending on user input, it updates the status of the assignment in the dictionary
            self.dictionary[course][task]["Completed"] = True
            print(f"{task} marked as complete")
        elif choice == "i":
            self.dictionary[course][task]["Completed"] = False
            print(f"{task} marked as incomplete")
        else:
            print("Invalid input")

    def view_course(self): # Function to view all courses
        if not self.dictionary: # Checking if there are courses added
            print("No course added yet.")
            return
        print("\nYour Courses")
        for course in self.dictionary: # Loops through the dictionary and prints each course name
            print("-", course)
    
    def view_assignments(self, course): # Function to view assignments in a specific course
        course = self.format_course(course) # Calls the format_course function to format the course name
        if course not in self.dictionary:
            print(f"{course} does not exist")
            return
        assignment = self.dictionary[course] # Gets the assignments for the specifies course
        if not assignment: # Checks if there are any tasks added, if not it prints a message to user
            print(f"No assignments added yet in {course}")
            return
        print(f"\nAssignments in {course}:")
        for task, info in assignment.items(): # Loops through the assignments and prints each task with its deadline and completion satus
            if self.is_overdue(course, task): # Calls the is_overdue function to check if the assignment is overdue
                status = "( ⚠️ ) Overdue"
            elif info["Completed"]:
                status = "( ✅ ) Completed"
            else:
                status = "( ❌ ) Not Completed"
            print(f"- {task}: Due Date - {info['Due Date']} [{status}]")

    def search_assignments(self, name): # Function to search for assignments by name
        f = False
        for course, tasks in self.dictionary.items(): # Loops through the course and its assignments
            for task in tasks: # A nested loop to go through all the assigments in the course to check for a match
                if name.lower() in task.lower(): 
                    print(f"Found {task} in {course}")
                    f = True
        if not f:
            print(f"No assignment found with the name: {name}")
    
    def is_overdue(self, course, task): # Function that returns True if an assignment is overdue
        due_str = self.dictionary[course][task]['Due Date']
        due = datetime.datetime.strptime(due_str, "%Y-%m-%d %H:%M") # Converts the due date string into a datetime object
        return due < datetime.datetime.now() # Compares the due date with the current date and time, return True if the due date is earlier than the current date and time
    

    def sort_assignments(self, course): # Function to sort assignments by due date
        course = self.format_course(course) # Formats the course name using the format_course function
        if course not in self.dictionary: # Checks if course does not exist
            print(f"{course} does not exist")
            return
        tasks = self.dictionary[course]
        if not tasks: # Checks if there are any tasks assigned to the course, and prints a message if there are none
            print(f"No assignments added yet in {course}")
            return
        lst = []
        for task, info in self.dictionary[course].items(): # Loops through assignments, and creates a tuple of due date and task name for each assignment
            due = datetime.datetime.strptime(info['Due Date'], "%Y-%m-%d %H:%M")
            lst.append((due,task)) # Appends the tuple to a list
        lst.sort() # Sorts the list of tuples based on the due date
        print(f"Assignments in {course} sorted by due date:")
        for due, task in lst: # Loops through the sorted list and prints each assignment with its due date
            print(f"- {task}: Due Date - {due.strftime('%Y-%m-%d %H:%M')}")
    
    def save_to_file(self, filename = "schedule.json"): # Function to save the schedule to a JSON file
        import json # Imports the json module
        with open(filename, "w") as f: # Opend the specific file in write mode
            json.dump(self.dictionary, f, indent = 4) # Uses json.dump to write the dictionary to the file in JSON format with indentation for readability
        print(f"Saved scheule")

    def load_from_file(self, filename = "schedule.json"): # Function to load the schedule from a JSON file
        import json # Imports the json module
        try: # Tries to open the file in read mode, throws a FileNotFoundError if the file does not exist
            with open(filename, "r") as f: # Opens the file in read mode
                self.dictionary = json.load(f) #json.load reads the JSON data from the file and convert it back to a python dictionary
            print("Schedule loaded successfully")
        except FileNotFoundError:
            print("No file found")
    
    def schedule_file(self, filename = "schedule.txt"): # Function to save the schedule to a text file
        if not self.dictionary: # Checks if the dictionary is empty, and prints a message if dicitionary is empty
            print("No schedule to save")
            return
        with open(filename, "w") as f: # Opens the specified file in write mode
            for course, tasks in self.dictionary.items(): 
                # Loops through the dictionary and writes each course and its task to the file
                # The .items() method displays a list of a dictionary's key-value pairs, allowing one to access both the name of the course and its tasks
                f.write(f"Course: {course}\n")

                if not tasks: # If there are no tasks for the course, tasks is an empty dictionary, it writes "No assignment to the file"
                    f.write(" No assignment\n")
                else:
                    for task, info in tasks.items(): # Loops through the tasks and writes each task with its due date and completion stats to the file
                        # tasks.items() returns a list of key-value pairs for the tasks in the course, allowing access to both the tasks name and its information
                        overdue = self.is_overdue(course,task)
                        status = "Overdue" if overdue else ("Completed" if info['Completed'] else "Not Completed") # Ternary operator to determine the staus of the assignment
                        f.write(f" - {task}: Due Date - {info['Due Date']} - [{status}] \n")
                f.write("\n") # Adds a newline for readability between coourses
        print(f"Schedule saved to {filename}")
    def __str__(self):
        return str(self.dictionary) # Returns the string of the dictionary when printed 


Student_1 = Assignment() # Creating an instance of class
Student_1.main_menu() # Calling the main menu function to start the program
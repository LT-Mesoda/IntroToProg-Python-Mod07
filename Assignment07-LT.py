# -------------------------------------------------------------------------- #
# Title: Assignment07
# Desc: This assignment demonstrates using data classes
# with structured error handling
# Change Log: (Who, When, What)
# Long Tran, 11/25/2026, Created Script
# -------------------------------------------------------------------------- #

import json
import _io

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
students: list = []  # a table of student data
menu_choice: str  # Hold the choice made by the user.

# Created Person class:
class Person:
    # Added first and last name properties to constructor
    def __init__(self,first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name
        
    @property #getter for first name
    def first_name(self):
        return self.__first_name.title()
    
    @first_name.setter # setter for first name
    def first_name(self, value: str):
        if value.isalpha() or value == "":
            self.__first_name = value
        else:
            raise ValueError("First name should not contain numbers.")

    @property # getter for last name
    def last_name(self):
        return self.__last_name.title()
    
    @last_name.setter # setter for last name
    def last_name(self, value: str):
        if value.isalpha() or value == "":
            self.__last_name = value
        else:
            raise ValueError("Last name should not contain numbers.")
            
    def __str__(self):
        return f"{self.first_name},{self.last_name}"

# Student class inherits from Person class
class Student(Person):
    def __init__(self,first_name: str = "", last_name: str = "", 
                 course_name: str = ""):
        
        # Call Person constructor and pass first_name and last_name data
        super().__init__(first_name = first_name, last_name = last_name)
        
        # Assign course_name property to course_name parameter
        self.course_name = course_name
        
    @property # getter for course name
    def course_name(self):
        return self.__course_name.title()
    
    @course_name.setter # setter for course name
    def course_name(self, value: str):
        self.__course_name = value
        
    def __str__(self) -> str:
        return (f'Student: {self.first_name} {self.last_name},' 
               f' Course: {self.course_name}')

# Processing --------------------------------------- #
class FileProcessor:
    """
    A collection of processing layer functions that work with Json files
    """
    @staticmethod
    def read_data_from_file(file_name: str):
        """ 
        This function reads data from json file and loads it into a list 
        of dictionary rows then returns the list filled with student data.
        :param file_name: string data with name of file to read from
        """
        file = None

        try:
            # Get a list of dictionary rows from the data file
            file = open(file_name, "r")
            json_students = json.load(file)

            # Convert the list of dictionary rows into a list 
            # of Student objects
            student_objects = []
            
            # Convert dictionary data to Student data
            for student in json_students:
                student_obj = Student(
                    first_name = student["FirstName"],
                    last_name = student["LastName"],
                    course_name = student["CourseName"]
                    )
                student_objects.append(student_obj)

        except Exception as e:
            IO.output_error_messages(
                message="Error: There was a problem with reading the file.",
                error=e
                )

        finally:
            if file is not None and file.closed == False:
                file.close()

        return student_objects

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """ This function writes data to a json file with data from a 
        list of dictionary rows

        :param file_name: string data with name of file to write to
        :param student_data: list of dictionary rows to be writen to the file
        :return: None
        """
        file = None

        try:
            student_json: list = []
            # convert student objects into dictionaries
            for student in student_data: 
                student_dict: dict = {"FirstName": student.first_name,
                                   "LastName": student.last_name,
                                   "CourseName": student.course_name
                                   }
                student_json.append(student_dict)
            file = open(file_name, "w")
            json.dump(student_json, file, indent=2)

            IO.output_student_and_course_names(student_data)
        except Exception as e:
            message = "Error: There was a problem with writing to the file.\n"
            message += "Check that the file is not open by another program."
            IO.output_error_messages(message=message,error=e)
        finally:
            if file is not None and file.closed == False:
                file.close()


# Presentation --------------------------------------- #
class IO:
    """
    A collection of presentation layer functions that manage user 
    input and output
    """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """ This function displays the a custom error messages to the user

        :return: None
        """
        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """ This function displays the menu of choices to the user
        :return: None
        """
        print()
        print(menu)
        print()  # Adding extra space to make it look nicer.

    @staticmethod
    def input_menu_choice():
        """ This function gets a menu choice from the user
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1","2","3","4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            # Not passing e to avoid the technical message
            IO.output_error_messages(e.__str__())  

        return choice

    @staticmethod
    def output_student_and_course_names(student_data: list):
        """ This function displays the student and course names to the user

        :param student_data: list of dictionary rows to be displayed
        :return: None
        """

        print("-" * 50)
        for student in student_data:

            print(f'Student {student.first_name} '
                  f'{student.last_name} is enrolled in '
                  f'{student.course_name}')

        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """ This function gets the student's first name and last name, 
            with a course name from the user

            :param student_data: list of dictionary rows to be filled 
            with input data

            :return: list
        """

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")

            # Use a Student objects instead of a dictionary objects
            student = Student(
                first_name = student_first_name,
                last_name = student_last_name,
                course_name = course_name
                )

            student_data.append(student)
            print()
            print(f"You have registered {student_first_name} " 
                  f"{student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_messages(message=
                            "One of the values was the correct type of data!",
                            error=e
                            )
        except Exception as e:
            IO.output_error_messages(message=
                            "Error: There was a problem with your" 
                            "entered data.",
                            error=e)
        return student_data


# Start of main body

# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file
students = FileProcessor.read_data_from_file(file_name=FILE_NAME)

# Present and Process the data
while (True):

    # Present the menu of choices
    IO.output_menu(menu=MENU)

    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":
        students = IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_and_course_names(students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, 
                                         student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")

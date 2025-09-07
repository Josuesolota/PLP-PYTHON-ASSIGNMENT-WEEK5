#Object-Oriented Programming (OOP) Assignment SolutionThis repository contains the Python code for the OOP assignment solution.

The code is divided into two sections, corresponding to the two (2) activities of the assignment.

#Activity 1:
Design Your Own ClassFor this activity, a class hierarchy was created to represent smartphones.Smartphone: 
This is the base class. It has attributes such as brand, model, os, and battery_level. It includes methodsto display information, use an app, and charge the battery.
GamingSmartphone: 
This class inherits from Smartphone and is an example of inheritance. It adds a specific attribute (gpu_model) and overrides the display_info() method to include the 
GPU information. It also adds a unique method (play_game()) that consumes more battery, reflecting gaming use.

#Activity 2:
Polymorphism ChallengeTo demonstrate polymorphism, several classes were created to represent vehicles.
Vehicle: A base class that defines the move() method.Car, Plane, 
Bicycle: Each of these classes inherits from Vehicle and implements its own move() method. Although the method name is the same, its functionality is different for each class. 
The main code demonstrates polymorphism by iterating through a list of vehicles and calling move() on each one, with Python determining the correct function to execute at runtime.
How to Use the CodeYou can copy the content of the oop_assignment.py file into a new Python file on your system. Then, run the file to see the output. To submit your assignment, 
create a new repository on GitHub, upload this file, and ensure the repository is public so it can be reviewed.

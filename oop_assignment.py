# --- Activity 1: Design my Class (Smartphone) ---

# The base class representing a generic smartphone.
class Smartphone:
    """
    A class to represent a smartphone.
    """
    def __init__(self, brand, model, os, battery_level):
        """
        The constructor to initialize the Smartphone object.

        Args:
            brand (str): The smartphone's brand (e.g., 'Samsung').
            model (str): The smartphone's model (e.g., 'Galaxy S21').
            os (str): The operating system (e.g., 'Android').
            battery_level (int): The initial battery level (0-100).
        """
        self.brand = brand
        self.model = model
        self.os = os
        self.battery_level = battery_level

    def display_info(self):
        """
        Displays the complete information of the smartphone.
        """
        print(f"Device Information:")
        print(f"  Brand: {self.brand}")
        print(f"  Model: {self.model}")
        print(f"  OS: {self.os}")
        print(f"  Battery: {self.battery_level}%")

    def use_app(self, app_name):
        """
        Simulates using an app, decreasing the battery level.
        """
        self.battery_level = max(0, self.battery_level - 10)
        print(f"Using {app_name}. Current battery: {self.battery_level}%")

    def charge(self):
        """
        Simulates charging the smartphone, increasing the battery level.
        """
        self.battery_level = min(100, self.battery_level + 20)
        print(f"Charging... Current battery: {self.battery_level}%")

# A class that inherits from Smartphone, demonstrating inheritance.
class GamingSmartphone(Smartphone):
    """
    A subclass of Smartphone specialized for gaming.
    """
    def __init__(self, brand, model, os, battery_level, gpu_model):
        """
        Constructor for the GamingSmartphone, which includes a GPU model.
        """
        # Calls the parent class's constructor to initialize inherited attributes.
        super().__init__(brand, model, os, battery_level)
        self.gpu_model = gpu_model

    def display_info(self):
        """
        Overrides the display_info() method to include GPU information.
        This is an example of overriding polymorphism.
        """
        super().display_info()
        print(f"  GPU: {self.gpu_model}")

    def play_game(self, game_name):
        """
        Simulates running a game, which consumes more battery.
        """
        self.battery_level = max(0, self.battery_level - 25)
        print(f"Playing {game_name}. Optimized for gaming. Current battery: {self.battery_level}%")

# --- Activity 2: Polymorphism Challenge ---

# Base class that defines the standard "move" behavior.
class Vehicle:
    def move(self):
        """
        Generic move method. This is the method that will be overridden.
        """
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    """
    A class representing a car.
    """
    def move(self):
        """
        Overrides the move() method for a car.
        """
        print("The car is driving on the road.")

class Plane(Vehicle):
    """
    A class representing a plane.
    """
    def move(self):
        """
        Overrides the move() method for a plane.
        """
        print("The plane is flying in the sky.")

class Bicycle(Vehicle):
    """
    A class representing a bicycle.
    """
    def move(self):
        """
        Overrides the move() method for a bicycle.
        """
        print("The bicycle is being pedaled on the path.")

# --- Main Code Execution ---

if __name__ == "__main__":
    print("--- Activity 1 Demonstration (Classes and Inheritance) ---")
    
    # Creation of a Smartphone class object
    my_phone = Smartphone("Google", "Pixel 8", "Android", 85)
    my_phone.display_info()
    my_phone.use_app("Instagram")
    my_phone.charge()
    
    print("\n" + "-"*50 + "\n")
    
    # Creation of a GamingSmartphone class object (Inheritance)
    my_gaming_phone = GamingSmartphone("ROG", "Phone 7", "Android", 95, "Adreno 740")
    my_gaming_phone.display_info()
    my_gaming_phone.play_game("Fortnite")
    my_gaming_phone.charge()

    print("\n" + "-"*50 + "\n")
    print("--- Activity 2 Demonstration (Polymorphism) ---")
    
    # Creates a list of different objects, but all with the move() method
    vehicles = [Car(), Plane(), Bicycle()]
    
    # Iterates over the list and calls the same method (move()) for each object.
    # Python determines the correct behavior at runtime.
    for vehicle in vehicles:
        vehicle.move()

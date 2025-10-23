# define the athlete class to represent an athlete and their details
class Athlete:
    def __init__(self, name, training_plan, current_weight, weight_class, competitions_entered, private_coaching_hours):
        # initialize the athlete's attributes
        self.name = name  # athlete's name
        self.training_plan = training_plan  # training plan (beginner, intermediate, elite)
        self.current_weight = current_weight  # current weight in kilograms
        self.weight_class = weight_class  # competition weight class
        self.competitions_entered = competitions_entered  # number of competitions entered this month
        self.private_coaching_hours = private_coaching_hours  # number of private coaching hours

    # maths to calculate the monthly costs for athlete's entered
    def calculate_costs(self):
        # define costs based on the athlete's training plan
        if self.training_plan.lower() == "beginner":
            training_cost = 25.0 * 4  # the beginner plan costs £25 per week (going off there being 4 weeks in a month)
        elif self.training_plan.lower() == "intermediate":
            training_cost = 30.0 * 4  # the intermediate plan costs £30 per week
        elif self.training_plan.lower() == "elite":
            training_cost = 35.0 * 4  # the elite plan costs £35 per week
        else:
            training_cost = 0.0  # default cost if the training plan is invalid

        # calculate competition and private coaching costs
        competition_cost = self.competitions_entered * 22.0  # each competition costs £22
        private_coaching_cost = self.private_coaching_hours * 9.50  # private coaching costs £9.50 per hour
        total_cost = training_cost + competition_cost + private_coaching_cost  # total monthly cost calculation
        
        # returns a dictionary containing all the costs
        return {
            "training_cost": training_cost,
            "competition_cost": competition_cost,
            "private_coaching_cost": private_coaching_cost,
            "total_cost": total_cost
        }

    # method used to compare the athlete's current weight to their competition's weight class
    def weight_comparison(self):
        # define weight categories and their upper limits in kilograms (kg)
        weight_limits = {
            "Flyweight": 66,
            "Lightweight": 73, 
            "Light-Middleweight": 81,
            "Middleweight": 90,
            "Light-Heavyweight": 100,
            "Heavyweight": float('inf')  # heavyweight has no upper limit
        }

        # get the upper weight limit for the athlete's selected weight class
        upper_limit = weight_limits.get(self.weight_class, 0)

        # comparing the athlete's current weight to the weight class limit
        if self.current_weight < upper_limit:
            status = f"Underweight for {self.weight_class}"  # athlete is underweight for their category
        elif self.current_weight > upper_limit:
            status = f"Overweight for {self.weight_class}"  # athlete is overweight for their category
        else:
            status = f"At Just Right Weight for {self.weight_class}"  # athlete is at the perfect weight for their category
        
        # return the weight comparison status
        return status

# function used to get a positive integer (number) input from the user
def get_positive_integer(prompt, max_value=None):
    while True:
        try:
            # prompt the user for input and convert it to an integer value
            value = int(input(prompt))
            if value < 0:
                print("Please Enter a Positive Integer.")  # makes sure the value is positive
                continue
            if max_value is not None and value > max_value:
                print(f"Value Cannot Exceed {max_value}. Please Try Again.")  # makes sure the value does not exceed the maximum allowed
                continue
            return value  # return valid integer
        except ValueError:
            print("Invalid Input. Please Enter a Valid Integer.")  # handle invalid input (non-integer values)

# function to get a positive float input from the user
def get_float(prompt):
    while True:
        try:
            # prompt the user for input and convert it to a float value
            value = float(input(prompt))
            if value < 0:
                print("Please Enter a Positive Number.")  # ensure the value is positive
                continue
            return value  # return the valid float
        except ValueError:
            print("Invalid input. Please Enter a Valid Number.")  # handle invalid input (non-numeric values)

# function to get the athlete's training plan from the user
def get_training_plan():
    while True:
        # prompt the user for the training plan and convert it to lowercase characters
        plan = input("Enter Athlete's Training Plan (Beginner/Intermediate/Elite): ").lower()
        if plan in ["beginner", "intermediate", "elite"]:
            return plan.capitalize()  # return the training plan in capitalized form
        print("Invalid Training Plan. Please Enter One Of The Following: Beginner, Intermediate, or Elite")  # handle invalid input

# function to determine the athlete's weight class based on their current weight
def get_weight_class(current_weight):
    # define weight categories and their upper limits in kilograms
    weight_limits = {
        "Flyweight": 66,
        "Lightweight": 73,
        "Light-Middleweight": 81,
        "Middleweight": 90,
        "Light-Heavyweight": 100,
        "Heavyweight": float('inf')  # heavyweight has no upper limit
    }

    # determine the weight class based on the athlete's current weight
    for category, limit in weight_limits.items():
        if current_weight <= limit:
            return category  # return the appropriate weight class
    return "Heavyweight"  # default to heavyweight if no other category matches

# function to create a new athlete by gathering input from the user
def create_athlete():
    # get the athlete's name and surname
    name = input("Enter Athlete's Full Name: ")
    
    # get the athlete's training plan
    training_plan = get_training_plan()
    
    # get the athlete's current weight
    current_weight = get_float("Enter Current Weight (kg): ")
    
    # automatically assign the weight class based on the current weight
    weight_class = get_weight_class(current_weight)
    print(f"Assigned Weight Class: {weight_class}")

    # check if the athlete can enter competitions (only intermediate and elite athletes are allowed to compete)
    if training_plan.lower() in ["beginner"]:
        competitions_entered = 0  # beginner athletes cannot enter competitions
        print("Beginner Athletes Cannot Enter Competitions. Setting to 0.")
    else:
        competitions_entered = get_positive_integer("Enter Number of Competitions Entered This Month: ") # asking user to enter number of competitions entered in the given month

    # handle private coaching hours (5 hours per week maximum)
    while True:
        private_coaching_hours = get_positive_integer("Enter Number of Private Coaching Hours (Max = 5): ") # asking user to enter number of private coaching hours they want, with the maximum being 5
        if private_coaching_hours <= 5:
            break  # exit loop if the input is valid
        print("Private Coaching Hours Cannot Be More Than 5. Please Try Again.")  # handle invalid input if user enters value above 5

    # create and return a new athlete object with the gathered details
    return Athlete(name, training_plan, current_weight, weight_class, competitions_entered, private_coaching_hours)

# function to display detailed information about an athlete
def display_athlete_info(athlete):
    # calculate the athlete's costs
    costs = athlete.calculate_costs()
    
    # display athlete's basic information
    print(f"\nAthlete Name: {athlete.name}")
    print(f"Training Plan: {athlete.training_plan}")
    print(f"Current Weight: {athlete.current_weight} kg")
    print(f"Weight Class: {athlete.weight_class}")
    
    # display the itemized costs
    print("\nItemized Costs:")
    print(f"Training Cost: £{costs['training_cost']:.2f}")
    print(f"Competition Cost: £{costs['competition_cost']:.2f}")
    print(f"Private Coaching Cost: £{costs['private_coaching_cost']:.2f}")
    print(f"Total Cost: £{costs['total_cost']:.2f}")

    # display athlete's weight comparison status
    weight_status = athlete.weight_comparison()
    print(f"Weight Comparison Status: {weight_status}\n")

# function used to print an invoice for the athlete
def print_invoice(athlete):
    print("\n=== North Sussex Judo Invoice ===")
    display_athlete_info(athlete)  # display the athlete's information
    print("Thank You For Using The North Sussex Judo Application!")
    print("===============================\n")

# main function to run the program
def main():
    # pre-existing athletes (famous judoka from my research)
    athletes = [
        Athlete("Teddy Riner", "Elite", 128.0, "Heavyweight", 2, 5),  # Teddy Riner is a French heavyweight judoka
        Athlete("Ryoko Tani", "Elite", 48.0, "Flyweight", 3, 4),      # Ryoko Tani is a Japanese flyweight judoka (she is also a politician)
        Athlete("Kosei Inoue", "Intermediate", 81.0, "Light-Middleweight", 1, 3)  # Kosei Inoue is also a Japanese judoka, except he is light-middleweight
    ]

    # display program title
    print("North Sussex Judo Training Fee Calculator")

    # main program loop
    while True:
        # display all the main menu options
        print("\nMain Menu:")
        print("1. Add Athlete")
        print("2. Display Athlete Info")
        print("3. Exit")
        
        # ask for user input
        choice = input("Choose An Option (1-3): ")
        
        # handling user input
        if choice == '1':
            # adding a new athlete
            athlete = create_athlete()
            athletes.append(athlete)  # add the new athlete to the list
            print("\nAthlete Added Successfully!")
            print("Now Printing Invoice. . .")
            print_invoice(athlete)  # prints the invoice for the new athlete
        
        elif choice == '2':
            # display information about already registered athletes
            if not athletes:
                print("No Athletes Registered Yet.\n")  # what gets printed in the 'what if' scenario where no athletes are registered
                continue
            
            # loop to allow the user to view multiple athletes
            while True:
                print("\nRegistered Athletes:")
                for index, athlete in enumerate(athletes):
                    print(f"{index + 1}. {athlete.name}")  # display the list of athletes
                
                # prompt to get the user's input
                selected_index = get_positive_integer("Select An Athlete (by number) to Display Their Info (or enter 0 to return to Main Menu): ") - 1 # what is printed when asking the user to select an athlete
                
                if selected_index == -1:
                    break  # returns to the main menu if the user enters "0"
                elif 0 <= selected_index < len(athletes):
                    display_athlete_info(athletes[selected_index])  # displays the selected athlete's information
                    # asking if the user wants to see another athlete
                    another = input("\nWould You Like to See Another Athlete?\n1 for Yes, 2 for Main Menu: ") # prompt that gets printed onto the screen
                    if another == '1':
                        continue  # display the list of athletes again if the user enters "1"
                    elif another == '2':
                        break  # returns to the main menu if the user enters "2"
                    else:
                        print("Invalid Input. Please Enter 1 for Yes or 2 for Main Menu.")  # what is printed if the user inputs something that isn't valid
                else:
                    print("Invalid Selection. Please Try Again.\n")  # what is printed if the selection handle is invalid
        
        elif choice == '3':
            # exits the program if the user enters "3"
            print("Exiting The Program. Goodbye!")
            break
        
        else:
            # what is printed if the user enters something invalid
            print("Invalid Input. Please Try Again.\n")

# run the program if this script is executed directly
if __name__ == "__main__":
    main()
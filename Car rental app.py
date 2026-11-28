# Simple Car Rental App

# List of cars available in the rental system
cars = {
    1: {"name": "Toyota Corolla", "price": 50, "available": True},
    2: {"name": "Honda Civic", "price": 60, "available": True},
    3: {"name": "Hyundai i20", "price": 45, "available": True},
    4: {"name": "Suzuki Swift", "price": 40, "available": True},
    5: {"name": "Tesla Model 3", "price": 120, "available": True}
}

# Store rented cars
rented_cars = {}


# Function to display available cars
def display_cars():
    print("\n--- Available Cars ---")

    for car_id, car in cars.items():
        if car["available"]:
            print(
                f"{car_id}. {car['name']} - "
                f"${car['price']} per day"
            )


# Function to rent a car
def rent_car():
    display_cars()

    try:
        car_id = int(input("\nEnter the car number you want to rent: "))

        if car_id not in cars:
            print("Invalid car number!")
            return

        if not cars[car_id]["available"]:
            print("Sorry, this car is already rented.")
            return

        days = int(input("How many days do you want to rent it for? "))

        if days <= 0:
            print("Rental days must be greater than zero.")
            return

        # Calculate total cost
        total_cost = cars[car_id]["price"] * days

        # Update car availability
        cars[car_id]["available"] = False

        # Store rental information
        rented_cars[car_id] = days

        print(f"\nYou rented {cars[car_id]['name']} successfully!")
        print(f"Rental duration: {days} days")
        print(f"Total rental cost: ${total_cost}")

    except ValueError:
        print("Please enter a valid number!")


# Function to return a car
def return_car():
    print("\n--- Rented Cars ---")

    if not rented_cars:
        print("No cars are currently rented.")
        return

    for car_id, days in rented_cars.items():
        car = cars[car_id]
        print(f"{car_id}. {car['name']} - Rented for {days} days")

    try:
        car_id = int(input("\nEnter the car number you want to return: "))

        if car_id not in rented_cars:
            print("This car is not currently rented.")
            return

        # Calculate rental cost
        days = rented_cars[car_id]
        price = cars[car_id]["price"]
        total_cost = days * price

        # Make car available again
        cars[car_id]["available"] = True

        # Remove rental record
        del rented_cars[car_id]

        print(f"\n{cars[car_id]['name']} returned successfully!")
        print(f"Rental duration: {days} days")
        print(f"Total bill: ${total_cost}")

    except ValueError:
        print("Please enter a valid car number!")


# Main program
def main():
    while True:
        print("\n============================")
        print("     CAR RENTAL SYSTEM")
        print("============================")
        print("1. View Available Cars")
        print("2. Rent a Car")
        print("3. Return a Car")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            display_cars()

        elif choice == "2":
            rent_car()

        elif choice == "3":
            return_car()

        elif choice == "4":
            print("Thank you for using our Car Rental System!")
            break

        else:
            print("Invalid choice! Please choose between 1 and 4.")


# Run the program
main()
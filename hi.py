def greet_user():
    name= input("Enter your fulll name: ")

    space_position = name.find(" ")

    first_name= name[:space_position]
    second_name = name [space_position +1:]

    first_name = first_name.capitalize()
    second_name = second_name.capitalize()

    print("Hi", first_name, second_name)

greet_user()

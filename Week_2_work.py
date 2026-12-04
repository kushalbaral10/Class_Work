#TASK 1

#BMI calculator
# def bmi_calculator():
#     name=input("Enter your name: ")
#     weight = float(input("Enter your weight in kg: "))
#     height = float(input("Enter your height in meters: "))

#     bmi = weight / (height ** 2)

#     if bmi < 18.5:
#         category = "Underweight"

#     elif bmi < 25:
#         category = "Normal"

#     elif bmi < 30:
#         category = "Overweight"

#     else:
#         category = "Obese"

#     print(f"\nHi {name}!")
#     print(f"Your BMI is {bmi:.2f}")
#     print(f"You are {category}.")

# bmi_calculator()


#TASK 2

# Grade Classifier

# Student_marks = input("Enter student scores (separated by commas): ")

# scores = Student_marks.split(",")

# for score in scores:
#     score = float(score)

#     if score >= 90:
#         grade = "A"

#     elif score >= 80:
#         grade = "B"

#     elif score >= 70:
#         grade = "C"

#     elif score >= 60:
#         grade = "D"

#     else:
#         grade = "F"

#     print(f"Your Score is {score:.1f} and Your Grade is {grade}")



#TASK 3

#BOOK MANAGEMENT SYSTEM

books = []

def add_book(title, author):

    # Check if book already exists
    for book in books:
        if book["title"].lower() == title.lower():
            print("Book already exists!")
            return

    # Add book to list
    new_book = {
        "title": title,
        "author": author
    }

    books.append(new_book)

    print(f"Book added: {title} by {author}")


def remove_book(title):

    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            print(f"Book removed: {title}")
            return

    print("Book not found!")


def search_book(title):

    for book in books:
        if book["title"].lower() == title.lower():
            print(f"Book found: {book['title']} by {book['author']}")
            return

    print("Book not found!")


# Main program
while True:

    user_input = input("\nEnter command (Formate: Add Book name, Aurther name ): ").strip()

    if user_input.upper() == "EXIT":
        print("Thank you for using Book Management System!")
        break

    elif user_input.upper().startswith("ADD "):

        details = user_input[4:].split(",", 1)

        if len(details) == 2 and details[0].strip() and details[1].strip():
            title = details[0].strip()
            author = details[1].strip()

            add_book(title, author)

        else:
            print("Invalid input. Use ADD title, author")

    elif user_input.upper().startswith("REMOVE "):

        title = user_input[7:].strip()

        if title:
            remove_book(title)
        else:
            print("Please enter a book title.")

    elif user_input.upper().startswith("SEARCH "):

        title = user_input[7:].strip()

        if title:
            search_book(title)
        else:
            print("Please enter a book title.")

    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH.")


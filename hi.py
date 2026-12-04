




# def greet_user():
#     name= input("Enter your fulll name: ")

#     space_position = name.find(" ")

#     first_name= name[:space_position]
#     second_name = name [space_position +1:]

#     first_name = first_name.capitalize()
#     second_name = second_name.capitalize()

#     print("Hi", first_name, second_name)

# greet_user()


# def fahrenheit_to_celsius(fahrenheit):
#     celsius=(fahrenheit-32)*5/9
#     return celsius

# def celsius_to_fahrenheit(celsius):
#     fahrenheit=(celsius*5/9)+32
#     return fahrenheit

# def temperature_conveter():
#     temperature=input("Enter temperature (e.g., F51 or C11):")

#     if len(temperature)<2:
#         print("Invalid input. Please enter the correct formate with 'C' or 'F' prefix")

#     elif temperature[0] == 'F':
#                 fahrenheit = float(temperature[1:])
#                 celsius = fahrenheit_to_celsius(fahrenheit)
    
#                 print(f"{temperature} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

#     elif temperature[0] == 'C':
#                 celsius = float(temperature[1:])
#                 fahrenheit = celsius_to_fahrenheit(celsius)
    
#                 print(f"{temperature} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")

#     else:
#                 print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")

#     return temperature


# temperature_conveter()

#---------------------------------------

#Task 2 2026/11/29

# strings = ['Hello','World','Python']
# print(''.join(strings))
# print(','.join(strings))
# print('\n'.join(strings))


#-----------------------------------------

#Task 3 2026/11/29

# L = [1,2,2,3]
# L2 = [4,5]

# L.append(4)
# last_item= L.pop()
# index = L.index(2)
# count= L.count(2)
# L.extend(L2)
# combined_list = L + L2

# L.insert(1,2)
# L.remove(2)
# L.pop(2)





# 2026/12/5
# Task 4
# data = open("junk.txt") # Default is open for reading
# for line in data: # Processes file line by line
#     print(line[0:3]) # Print the line without its final \n char
# data.close()# Do not need the file any more



#task 5
# infile = open("mean_temperature.txt", "r")

# mean_temps = []
# for line in infile:
#     data = line.split(' ')
#     mean_temp = float(data[3])
#     mean_temps.append(mean_temp)
# print(max(mean_temps))
# infile.close()



#Task 6
with open("christchurch_sunshine.csv", encoding="utf-8") as file:  
    line = file.readline()
    while line and line.strip():  
        line = file.readline()  
    file.readline() # Skip the section heading.  
    file.readline() # Skip the column header.  
    for line in file:  
 
        if not line.strip():  
            break
        fields = line.strip().split(",")  
        date = fields[1] 
        print(int(date[4:6]), int(date[6:8]), float(fields[3]))  


#Task 7
def process_data_line(line):  
    fields = line.strip().split(",")  
    date = fields[1]  
    month = int(date[4:6])  
    day = int(date[6:8])  
    sunshine = float(fields[3])  
    print(month, day, sunshine)  
 
with open("christchurch_sunshine.csv", encoding="utf-8") as file:  
    # Read through the station information until the first blank line.  
    line = file.readline()  
    while line and line.strip():  
        line = file.readline()  
 
    file.readline() # Skip the section heading.  
    file.readline() # Skip the column header.  
   
    for line in file:  
        if not line.strip():  
            break  
        process_data_line(line)

# Software Bug Tracking System

print("     SOFTWARE BUG TRACKING SYSTEM")
print("===================================\n")

# 1. Get bug information from the user
project_name = input("Enter project name: ")
bug_id = input("Enter Bug ID: ")
bug_description = input("Enter bug description: ")

# 2. Get bug severity
severity = int(input("Enter bug severity (1-5): "))

# 3. Get estimated fixing hours
fixing_hours = float(input("Enter estimated fixing hours: "))

# 4. Get developer's hourly rate
hourly_rate = float(input("Enter developer's hourly rate ($): "))

# 5. Check whether the bug is reproducible
reproducible = input("Is the bug reproducible? (yes/no): ")

# 6. Calculate estimated fixing cost
fixing_cost = fixing_hours * hourly_rate

# 7. Calculate testing time (25% of fixing hours)
testing_hours = fixing_hours * 0.25

# 8. Calculate total development time and cost
total_hours = fixing_hours + testing_hours
testing_cost = testing_hours * hourly_rate
total_cost = fixing_cost + testing_cost

# 9. Use comparison operators

# Check whether bug is critical
is_critical = severity >= 4

# Check whether fixing requires more than 8 hours
requires_long_fix = fixing_hours > 8

# Check whether total cost exceeds $1000
high_cost = total_cost > 1000

# Check whether bug requires urgent attention
urgent = is_critical and reproducible == "yes"

# 10. Display formatted bug report

print("\n===================================")
print("          BUG REPORT")
print("===================================")

print(f"Project Name       : {project_name}")
print(f"Bug ID             : {bug_id}")
print(f"Description        : {bug_description}")

print("-----------------------------------")
print(f"Severity Score     : {severity}/5")
print(f"Fixing Hours       : {fixing_hours:.2f} hours")
print(f"Hourly Rate        : ${hourly_rate:.2f}")
print(f"Reproducible       : {reproducible}")

print("-----------------------------------")
print(f"Fixing Cost        : ${fixing_cost:.2f}")
print(f"Testing Time       : {testing_hours:.2f} hours")
print(f"Testing Cost       : ${testing_cost:.2f}")
print(f"Total Hours        : {total_hours:.2f} hours")
print(f"Total Estimated Cost: ${total_cost:.2f}")

print("--------- BUG ANALYSIS ---------")

print(f"Critical Bug       : {is_critical}")
print(f"Requires > 8 Hours : {requires_long_fix}")
print(f"Cost Exceeds $1000 : {high_cost}")
print(f"Urgent Attention   : {urgent}")


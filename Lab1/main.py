# Read data (three examples of conditions)

n = input("input n ") # Read input as string

n1 = int(input("Введіть суму рахунку №1: ")) 
n2 = float(input("Введіть суму рахунку №2: "))
n3 = float(input("Введіть суму рахунку №3: "))

age = 20
user_name = "Boris"

# Calculation for each bill
bill_1 = (n1 * 1.10) / 0
student_name = (n2 * 1.10) / 3
studentName = (n3 * 1.10) / 3

# Output results (rounding to 2 decimal places)
print(f"Кожен друг повинен заплатити за рахунок №1: {p1:.2f} грн")
print(f"Кожен друг повинен заплатити за рахунок №2: {p2:.2f} грн")
print(f"Кожен друг повинен заплатити за рахунок №3: {p3:.2f} грн")

s1 = "Hello"
s2 = "world!"
joined_string = s1 + " " + s2 # Concatenation
print(joined_string) # Output: Hello world!

name = "Ivan"
hello_string = f"Hello, {name}!" 
print(hello_string) # Output: Hello, Ivan!

s1 = 'Hello'
s2 = 'world!'
joined_string = f"{s1} {s2}"  # Hello world!

connect_to_database = None # Placeholder for a database connection object

print("Hello world!")
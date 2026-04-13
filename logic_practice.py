# Name: Tobey
# Date: 4/12/26

# --- Task 1: Voting ---
age = int(input("How old are you? "))
if age >= 18:
    print("You can vote!")
else:
    print("Sorry, you are too young.")

# --- Task 2: Math Numbers ---
num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))
print(num1, "==", num2, "is", num1 == num2)
print(num1, "!=", num2, "is", num1 != num2)
print(num1, "<", num2, "is", num1 < num2)
print(num1, ">", num2, "is", num1 > num2)
print(num1, "<=", num2, "is", num1 <= num2)
print(num1, ">=", num2, "is", num1 >= num2)

# --- Task 3: And/Or/Not ---
weather = input("Is it raining? (yes/no): ")
umbrella = input("Do you have an umbrella? (yes/no): ")

if weather == "yes" and umbrella == "yes":
    print("You stay dry.")
if weather == "yes" or umbrella == "yes":
    print("At least you are thinking about the weather.")
if not weather == "yes":
    print("It is a nice day.")

# --- Task 4: Nested if ---
money = float(input("How much money do you have? "))
if money > 20:
    print("You can buy dinner!")
    if money > 50:
        print("You can even get dessert.")
else:
    print("Better eat at home.")

# --- Task 5: if-elif-else ---
score = int(input("What was your score? "))
if score >= 90:
    print("You got an A")
elif score >= 80:
    print("You got a B")
elif score >= 70:
    print("You got a C")
else:
    print("You failed.")

# --- Task 6: Math and Logic ---
items = int(input("How many items are you buying? "))
price = 10.0
total = items * price

if items > 5:
    print("You get a 2 dollar discount!")
    total = total - 2

print("Your total price is", total)
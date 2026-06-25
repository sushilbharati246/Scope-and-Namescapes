# 1. You have a list containing mixed data types represented as strings. Write a Python program
# using a filter() and lambda function to keep only the alphabetic items letters only and
# remove any numeric strings from the list." items = ['sql', '123', 'python']
items = ['sql','123','python']
alpha= filter(lambda x:x.isalpha(),items)
for i in alpha:
    print(i)

# 2. You are managing an e-commerce inventory database. Given a list of product dictionaries,
# write a Python program using a filter() and lambda function to extract and display only the
# products that are currently in stock (instock: True) 
products = [ {'id': 1, 'name': 'laptop','category': 'electronics', 'price': 1200, 'instock': True}, 
            {'id': 2, 'name': 'smartphone','category': 'electronics', 'price': 800, 'instock': False} 
            ]
in_stock = filter(lambda x: x['instock'] == True, products)
for i in in_stock:
    print(i)

# 3. Create a simple calculator program using Python functions.
# Create four separate functions: add(), subtract(), multiply(), and divide() Each function
# should take two numbers as parameters and return the result Create a main calculator()
# function that:
#  Displays a menu with options (Add, Subtract, Multiply, Divide, Exit)
#  Takes user input to select an operation
#  Gets two numbers from the user
#  Calls the appropriate function based on user choice
#  Displays the result
#  Continues until the user chooses to exit
#use tkinter to create a simple GUI for the calculator with buttons for each operation and input fields for the numbers.
# Function to add two numbers
def add(num1, num2):
    return num1 + num2
def subtract(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero is undefined."
    return num1 / num2
def calculator():
    while True:
        print("\n=== Calculator Menu ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = input("Select an operation (1-5): ").strip()
        if choice == '5':
            print("Exiting the calculator. Goodbye!")
            break
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter the first number: "))
                num2 = float(input("Enter the second number: "))
            except ValueError:
                print("Invalid input! Please enter numerical values.")
                continue
            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                result = divide(num1, num2)
                if isinstance(result, str):
                    print(result)
                else:
                    print(f"Result: {num1} / {num2} = {result}")
        else:
            print("Invalid choice! Please select a valid option from the menu.")
if __name__ == "__main__":
    calculator()


# 4. Create a function, remove_at_idx, with the following features:
#  Takes a list as its first argument.
#  Takes a positive index as its second argument.
#  Removes the element at the given index and decreases the index of all subsequent
# elements by one
#  Returns a new list
def remove_at_idx(lst, idx):
    new_list = lst.copy()  
    if 0 <= idx < len(new_list):
        del new_list[idx] 
    return new_list
numbers = [10, 20, 30, 40, 50]
result = remove_at_idx(numbers, 2)
print("Original List:", numbers)
print("New List:", result)


# 5. Define a function which can generate a list where the values are square of numbers between
# 1 and 20 (both included). Then the function needs to print the first 5 elements in the list.
def gen_squares():
    return list(map(lambda x: x**2, range(1, 21)))
squares = gen_squares()
print(squares[:5])

# 6. Given a list of course dictionaries, write a Python program using a lambda function to filter
# and display only those courses that belong to the 'history' genre. 
course = [ {'title': 'Ancient Civilizations', 'genre': 'history'},
           {'title': 'Corporate Finance', 'genre': 'commerce'},
             {'title':'Modern World History', 'genre': 'history'} ]
history= filter(lambda x: x['genre'] == 'history', course)
print(list(history))

# 7. You have a list of blacklisted domains. Write a Python program using a lambda function to
# filter a list of emails and return only the ones that are considered spam those that match any
# domain in the blacklist.
emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net','shyam.kumar@workcorp.com']
blacklist = ('@hooya.com', '@malware.net')
spam = filter(lambda x: x .endswith(blacklist), emails)
print(list(spam))

# 8. Applying a 20% discount to all items in a shopping cart: price = [100, 50, 200, 75] implement
# using lambda function
price = [100, 50, 200, 75]
discounted_price= list(map(lambda x:x*0.8, price))
print(discounted_price)
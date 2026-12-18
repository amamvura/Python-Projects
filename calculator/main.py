import art
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

#TODO- ADD THE 4 FUNCTIONS INTO A DICTIONARY
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

#TODO: Use dictionary to access operations
#(operations["*"](4, 8))

def calculator():
    print(art.logo)
    should_accumulate = True
    first_number = float (input("Please type n the first number: \n"))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = (input("Please type in the operator: \n"))
        second_number = float (input("Please type in the second number: \n"))
        result = operations[operation_symbol](first_number, second_number)
        print(f"{first_number} {operation_symbol} {second_number} = {result}")


        decision = (input(f"Type 'y' to continue with {result}, or type 'n' to start with a mew calculation"))

        if decision == "y":
            first_number = result
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()

calculator()












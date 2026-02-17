# Simple Python program: Greeting + Addition
def main():
    print("Welcome to my simple Python program!")

    # Ask the user for two numbers
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Add the numbers
    result = num1 + num2

    # Show the result
    print(f"The sum of {num1} and {num2} is {result}")


if __name__ == "__main__":
    main()
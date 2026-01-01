print("________calculator_________")
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("What kind of opereation do you want to perform?\npress \"+\" for adition\npress \"-\" for subtraction\npress \"*\" for multiplication\npress \"/\" for division")

    o = input("Enter your operation:")

    match o:
        case "+":
            print(f"the result is {a+b}")
        case "-":
            print(f"the result is {a-b}")
        case "*":
            print(f"the result is {a*b}")
        case "/":
            print(f"the result is {a/b}")
        case default:
            print("something went wrong")

except Exception:
    print("please enter a valid number for a and b")
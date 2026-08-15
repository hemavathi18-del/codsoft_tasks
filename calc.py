print("SIMPLE CALCULATOR")
print("-----------------")
num1=float(input("Enter a 1st value: "))
num2=float(input("Enter a 2nd value: "))
print("\nChoose a operation")
print("1.Addition(+)")
print("2.Subtraction(-)")
print("3.Multplication(*)")
print("4.Division(/)")

choice=input("\nEnter your choice(1-4):")
match choice:
    case "1":
        print("Result:",num1+num2)

    case "2":
        print("Result:",num1-num2)

    case "3":
        print("Result:",num1*num2)

    case "4":
        if num2!=0:
            print("Result:",num1/num2)
        else:
            print("Division by zero is not possible")

    case _:
        print("**Invalid Choice**")
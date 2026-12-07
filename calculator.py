while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    choice=int(input("Enter your choice: "))
    if choice==1:
        print(num1, "+", num2, "=", num1+num2)
    elif choice==2:
        print(num1, "-", num2, "=", num1-num2)
    elif choice==3:
        print(num1, "*", num2, "=", num1*num2)
    elif choice==4:
        if num2==0:
            print("Error: Division by zero is not allowed.")
        else:
            print(num1, "/", num2, "=", num1/num2)
    elif choice==5:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

        

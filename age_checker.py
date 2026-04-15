try:
    age = int(input("Enter your age: "))
    if age > 0:
        print("Valid age entered.")
    else:
        print("The age is not valid.")
        if age % 2 == 0:
            print("The age is even.")
        else:
            print("The age is odd.")
except:
    print("WRONG INPUT")